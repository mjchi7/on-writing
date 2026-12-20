#!/usr/bin/env python3
"""Run the plain-writing eval against the Claude API.

Steps:
  1. generate  Write one answer per case, with or without a style prompt.
  2. check     Run the rule checker (grader/check.py) on the answers.
  3. judge     Score each answer with the rubric (grader/judge_rubric.md), blind.
  4. pairwise  Ask a blind reader which of two answers it prefers.

Examples:
  pip install anthropic
  ant auth login            # or: export ANTHROPIC_API_KEY=...
  python3 run_eval.py generate --cond base
  python3 run_eval.py generate --cond v3 --prompt prompt/plain_writing_v3.md
  python3 run_eval.py check --cond base --cond v3
  python3 run_eval.py judge --cond base --cond v3
  python3 run_eval.py pairwise --a base --b v3

Answers go to results/gen/<cond>/<case>.md. Scores go to results/*.json.
"""
import argparse
import collections
import json
import random
import re
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import anthropic

ROOT = Path(__file__).resolve().parent
RES = ROOT / "results"
DEFAULT_MODEL = "claude-opus-5-5"
client = anthropic.Anthropic()  # retries 429/5xx by itself (max_retries=2)


def load_cases(sets):
    cases = []
    for name in sets:
        for line in (ROOT / "eval" / f"{name}.jsonl").read_text().splitlines():
            if line.strip():
                cases.append(json.loads(line))
    return cases


def reader(case):
    """The audience field tells the judges who reads the text. The writer never sees it."""
    return case.get("audience", "Not given. Assume the reader knows only what the request says.")


def ask(model, system, user, max_tokens=16000, effort=None):
    kwargs = dict(model=model, max_tokens=max_tokens,
                  messages=[{"role": "user", "content": user}])
    if system:
        kwargs["system"] = system
    if effort:
        kwargs["output_config"] = {"effort": effort}
    # Server-side fallback: if the model declines, the API reruns the request
    # on a fallback model inside the same call.
    resp = client.beta.messages.create(betas=["server-side-fallback-2026-07-01"],
                                       fallbacks="default", **kwargs)
    if resp.stop_reason == "refusal":
        raise RuntimeError(f"refused: {getattr(resp, 'stop_details', None)}")
    return "".join(b.text for b in resp.content if b.type == "text").strip()


def parse_json(text):
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    return json.loads(m.group(1) if m else text[text.find("{"): text.rfind("}") + 1])


def pmap(fn, items, workers):
    with ThreadPoolExecutor(max_workers=workers) as ex:
        return list(ex.map(fn, items))


# ---------- steps ----------

def cmd_generate(a):
    system = (ROOT / a.prompt).read_text() if a.prompt else None
    out = RES / "gen" / a.cond
    out.mkdir(parents=True, exist_ok=True)
    cases = [c for c in load_cases(a.sets) if a.overwrite or not (out / f"{c['id']}.md").exists()]

    def run(c):
        (out / f"{c['id']}.md").write_text(ask(a.model, system, c["prompt"], effort=a.effort))
        print("wrote", c["id"], file=sys.stderr)

    pmap(run, cases, a.workers)


def cmd_check(a):
    for cond in a.cond:
        r = subprocess.run([sys.executable, "-I", str(ROOT / "grader" / "check.py"), "--json",
                            str(RES / "gen" / cond)], capture_output=True, text=True, check=True)
        d = json.loads(r.stdout)
        words = sum(x["words"] for x in d.values())
        sents = sum(x["sentences"] for x in d.values())
        viol = sum(x["violations"] for x in d.values())
        fk = statistics.mean(x["fk_grade"] for x in d.values())
        acr = sum(x["undefined_acronyms"] for x in d.values())
        print(f"{cond:8} answers={len(d):3} words={words:6} avg_sentence={words / max(sents, 1):5.1f} "
              f"rule_hits_per_100w={100 * viol / max(words, 1):.2f} fk_grade={fk:4.1f} "
              f"undefined_acronyms={acr}")


def cmd_judge(a):
    rubric = (ROOT / "grader" / "judge_rubric.md").read_text()
    cases = {c["id"]: c for c in load_cases(a.sets)}
    items = [(cond, cid) for cond in a.cond for cid in cases
             if (RES / "gen" / cond / f"{cid}.md").exists()]

    def run(item):
        cond, cid = item
        text = (RES / "gen" / cond / f"{cid}.md").read_text()
        user = (f"Response id: x\n\n### USER REQUEST\n{cases[cid]['prompt']}\n\n"
                f"### READER\n{reader(cases[cid])}\n\n### RESPONSE TEXT\n{text}")
        j = parse_json(ask(a.judge_model, rubric, user))
        return {"cond": cond, "case": cid, **j}

    rows = pmap(run, items, a.workers)
    (RES / "judge.json").write_text(json.dumps(rows, indent=1))
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in rows:
        for d, v in r["scores"].items():
            by[r["cond"]][d].append(v)
    dims = sorted(next(iter(by.values())).keys())
    print("cond     " + " ".join(f"{d:>5}" for d in dims) + "  mean")
    for cond, s in by.items():
        means = [statistics.mean(s[d]) for d in dims]
        print(f"{cond:8} " + " ".join(f"{m:5.2f}" for m in means) + f"  {statistics.mean(means):.2f}")


PAIR_PROMPT = """Two responses to the request below follow. Read each one as a cold reader: an intelligent
adult who knows only what the READER line and the request say, has no other background in the
topic, and has not seen any earlier conversation. Too many definitions of terms that this reader
already knows also make a text slower to read. Do not use your own knowledge to fill gaps. A term
used before the text explains it, or a skipped step in an argument, stops this reader.
Decide which response this reader would rather receive. Judge these things, in this order:
1. Easy to follow: the reader can follow it in one read, with no stuck points.
2. It answers the request fully and correctly.
3. It is pleasant to read.
Do not reward length. Position A or B means nothing.
Return only JSON: {"winner": "A" | "B" | "tie", "strength": 1 | 2 | 3,
"easier_to_follow": "A" | "B" | "same", "reason": "<one sentence>"}"""


def cmd_pairwise(a):
    cases = load_cases(a.sets)
    rnd = random.Random(a.seed)

    def run(c):
        order = [a.a, a.b]
        rnd.shuffle(order)
        texts = [(RES / "gen" / o / f"{c['id']}.md").read_text() for o in order]
        user = (f"### USER REQUEST\n{c['prompt']}\n\n### READER\n{reader(c)}\n\n"
                f"### RESPONSE A\n{texts[0]}\n\n"
                f"### RESPONSE B\n{texts[1]}")
        j = parse_json(ask(a.judge_model, PAIR_PROMPT, user))
        win = "tie" if j["winner"] == "tie" else order["AB".index(j["winner"])]
        ef = j.get("easier_to_follow", "same")
        ef = ef if ef == "same" else order["AB".index(ef)]
        return {"case": c["id"], "winner": win, "strength": j.get("strength"),
                "easier_to_follow": ef, "reason": j.get("reason")}

    rows = pmap(run, cases, a.workers)
    (RES / f"pairwise_{a.a}_vs_{a.b}.json").write_text(json.dumps(rows, indent=1))
    print("winner:", dict(collections.Counter(r["winner"] for r in rows)))
    print("easier to follow:", dict(collections.Counter(r["easier_to_follow"] for r in rows)))


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    common = dict(sets=["cases", "holdout"], workers=6)

    g = sub.add_parser("generate")
    g.add_argument("--cond", required=True, help="name for this run, such as base or v3")
    g.add_argument("--prompt", help="system prompt file; omit for the baseline")
    g.add_argument("--model", default=DEFAULT_MODEL)
    g.add_argument("--effort", help="low | medium | high | xhigh | max")
    g.add_argument("--overwrite", action="store_true")

    c = sub.add_parser("check")
    c.add_argument("--cond", action="append", required=True)

    j = sub.add_parser("judge")
    j.add_argument("--cond", action="append", required=True)
    j.add_argument("--judge-model", default=DEFAULT_MODEL)

    w = sub.add_parser("pairwise")
    w.add_argument("--a", required=True)
    w.add_argument("--b", required=True)
    w.add_argument("--seed", default="pw")
    w.add_argument("--judge-model", default=DEFAULT_MODEL)

    for sp in (g, c, j, w):
        sp.add_argument("--sets", nargs="+", default=common["sets"])
        sp.add_argument("--workers", type=int, default=common["workers"])

    a = p.parse_args()
    {"generate": cmd_generate, "check": cmd_check, "judge": cmd_judge,
     "pairwise": cmd_pairwise}[a.cmd](a)


if __name__ == "__main__":
    main()
