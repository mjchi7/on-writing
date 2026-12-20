#!/usr/bin/env python3
"""Rule checker for plain writing.

Counts pattern hits that break the plain-writing rules. It finds surface
patterns only. The judge rubric (judge_rubric.md) covers what code cannot see.

Usage:
    python3 check.py FILE_OR_DIR [...]          # print a table
    python3 check.py --json FILE_OR_DIR [...]   # print JSON
"""
import json
import re
import sys
from pathlib import Path

# ---------- patterns ----------

CONTRAST = [
    # it's not X, it's Y / this isn't X. It's Y.
    r"\b(it|this|that|they|he|she|which)(\s+is|'s|’s|\s+are|'re|’re|\s+was)?\s*(not|n't|n’t)\b[^.?!\n]{0,80}?[,;:.—–-]\s*(it|this|that|they)('s|’s|\s+is|'re|’re|\s+are|\s+was)\b",
    r"\b(isn't|isn’t|aren't|aren’t|wasn't|wasn’t|is not|are not|was not)\b[^.?!\n]{0,60}?[.;—–]\s*(it|this|that|they)('s|’s|\s+is|\s+are|'re|’re|\s+was)\b",
    r"\bnot (just|only|merely|simply)\b[^.?!\n]{0,80}?\bbut( also)?\b",
    r"\bnot\b[^.?!\n,]{1,40},\s*but\b",
    r"\bmore than (just|a|an)\b",
    r"\bless about\b[^.?!\n]{0,60}\bmore about\b",
    r"\b(isn't|isn’t|is not) (the|a) (problem|point|question|goal|issue)\b",
    r",\s*not\s+[a-z][^.?!\n,]{0,40}[.?!]",  # "Y, not X."
]

RHETORIC = [
    r"(^|[.!?]\s+)(So |And |But )?(why|what|how|who)\b[^.?!\n]{0,80}\?\s+[A-Z]",  # Q followed by own answer
    r"\bhere'?s the (thing|catch|kicker|twist|truth|deal)\b",
    r"\bhere['’]s (why|what|how)\b",
    r"\bthe (result|answer|catch|kicker|twist|lesson|takeaway)\?",
    r"\blet that sink in\b",
    r"\bthat changes everything\b",
    r"\bspoiler\b",
    r"\bthe truth is\b",
    r"\bmake no mistake\b",
    r"\bin other words\b",
    r"\bsimply put\b",
    r"\bat its (core|heart)\b",
]

DECOR_WORDS = [
    "landscape", "journey", "tapestry", "realm", "ecosystem", "unlock", "unlocks", "unlocking",
    "unleash", "elevate", "elevates", "empower", "empowers", "empowering", "delve", "delves",
    "robust", "seamless", "seamlessly", "game-changer", "game changer", "pivotal", "vibrant",
    "testament", "cornerstone", "backbone", "paradigm", "leverage", "leverages", "leveraging",
    "utilize", "utilizes", "utilizing", "facilitate", "facilitates", "spearhead", "synergy",
    "holistic", "navigate", "navigating", "foster", "fostering", "underscore", "underscores",
    "showcase", "showcases", "boasts", "intricate", "meticulous", "embark", "harness",
    "supercharge", "north star", "deep dive", "double-edged", "silver bullet", "low-hanging",
    "moving parts", "heavy lifting", "secret sauce", "bread and butter", "rule of thumb",
    "on the table", "under the hood", "the bottom line", "the big picture", "in a nutshell",
    "lean into", "doubles down", "double down", "paves the way", "pave the way", "sweet spot",
    "guardrails", "guardrail", "muscle", "fuel", "fuels", "ignite", "thrive", "crucial",
]

FILLER = [
    "it's worth noting", "it is worth noting", "worth noting that", "it's important to note",
    "it is important to note", "it's important to remember", "essentially", "basically",
    "in today's", "at the end of the day", "needless to say", "it goes without saying",
    "ultimately", "truly", "genuinely", "incredibly", "absolutely",
]

PASSIVE = re.compile(
    r"\b(is|are|was|were|be|been|being|gets|got)\s+(\w+ly\s+)?(\w+ed|built|done|made|given|taken|"
    r"written|sent|shown|known|seen|held|kept|paid|run|set|put|left|lost|found|told|brought|"
    r"chosen|driven|thrown|broken|spoken|hidden)\b(?!\s+(to|that)\b)",
    re.I,
)
# common adjectives ending in -ed that are not passive
PASSIVE_EXCLUDE = {"based", "used", "supposed", "interested", "concerned", "involved", "tired",
                   "related", "required", "limited", "detailed", "advanced", "experienced",
                   "complicated", "distributed", "needed", "allowed", "expected", "designed",
                   "called", "named", "stuck"}

ING_TAIL = re.compile(r",\s+(ensuring|enabling|allowing|making|highlighting|underscoring|"
                      r"reflecting|creating|leading|resulting|giving|providing|helping|"
                      r"keeping|letting|turning|reducing|improving)\b", re.I)

NOUN_HIDE = re.compile(r"\b(perform|conduct|make|carry out|undertake|provide)\w*\s+(an?|the)\s+"
                       r"\w+(tion|ment|ance|ence|sis)\b", re.I)

EMDASH = re.compile(r"—|–| -- ")
SEMICOLON = re.compile(r";")


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`[^`]*`", " CODE ", text)
    return text


def sentences(text: str):
    # treat list items and headings as their own units
    units = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("|"):
            continue
        line = re.sub(r"^([-*+]|\d+[.)])\s+", "", line)
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", line):
            s = s.strip()
            if s:
                units.append(s)
    return units


def word_count(s: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.-]*", s))


def find_all(patterns, text, flags=re.I):
    """Return matches; when two patterns match the same span, keep one."""
    spans = []
    for p in patterns:
        for m in re.finditer(p, text, flags | re.M):
            if not any(m.start() < e and s < m.end() for s, e, _ in spans):
                spans.append((m.start(), m.end(), m.group(0).strip()[:90]))
    return [h for _, _, h in sorted(spans)]


def find_words(words, text):
    hits = []
    low = text.lower()
    for w in words:
        for m in re.finditer(r"(?<![a-z])" + re.escape(w) + r"(?![a-z])", low):
            hits.append(w)
    return hits


def syllables(word: str) -> int:
    """Rough English syllable count: groups of vowels, minus a silent final e."""
    w = word.lower().strip("'’.-")
    if not w:
        return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


def fk_grade(sents) -> float:
    """Flesch-Kincaid grade level: the US school grade a reader needs.
    It counts only word and sentence length, so it is a rough guide."""
    words = [w for s in sents for w in re.findall(r"[A-Za-z][A-Za-z'’-]*", s)]
    if not words or not sents:
        return 0.0
    syl = sum(syllables(w) for w in words)
    return round(0.39 * len(words) / len(sents) + 11.8 * syl / len(words) - 15.59, 1)


ACRONYM = re.compile(r"\b[A-Z][A-Z0-9]{1,5}s?\b")
COMMON_ACRONYMS = {"US", "UK", "EU", "OK", "AM", "PM", "AI", "API", "APIs", "ID", "IDs", "IT",
                   "TV", "PC", "CEO", "FAQ", "PDF", "URL", "HTML", "USD", "I", "A",
                   "KB", "MB", "GB", "TB", "MS", "CODE"}  # CODE replaces code in strip_code


def undefined_acronyms(text: str):
    """Acronyms that a cold reader meets with no expansion. An acronym counts as
    defined when it sits in brackets right after words, as in "time to live (TTL)",
    or when brackets with words follow it, as in "TTL (time to live)"."""
    out = []
    for m in ACRONYM.finditer(text):
        a = m.group(0)
        a = a[:-1] if a.endswith("s") else a  # CDNs -> CDN
        if a in COMMON_ACRONYMS or a in out:
            continue
        first = re.search(r"\b" + a + r"s?\b", text).start()
        near = text[max(first - 2, 0): first + len(a) + 3]
        if "(" + a in near or re.match(r"\s*\([a-z]", text[first + len(a):], re.I):
            continue
        out.append(a)
    return out


def check(text: str) -> dict:
    body = strip_code(text)
    sents = sentences(body)
    words = sum(word_count(s) for s in sents) or 1
    lens = [word_count(s) for s in sents]
    passive = [m.group(0) for m in PASSIVE.finditer(body)
               if m.group(3).lower() not in PASSIVE_EXCLUDE]
    bold_bullets = len(re.findall(r"^\s*([-*+]|\d+[.)])\s+\*\*[^*]+\*\*\s*[:—–-]", body, re.M))
    r = {
        "words": words,
        "sentences": len(sents),
        "avg_sentence_len": round(sum(lens) / max(len(lens), 1), 1),
        "long_sents_gt25": sum(1 for n in lens if n > 25),
        "very_long_gt30": sum(1 for n in lens if n > 30),
        "contrast": find_all(CONTRAST, body),
        "rhetoric": find_all(RHETORIC, body),
        "decor": find_words(DECOR_WORDS, body),
        "filler": find_words(FILLER, body),
        "passive": passive,
        "ing_tail": [m.group(0) for m in ING_TAIL.finditer(body)],
        "noun_hide": [m.group(0) for m in NOUN_HIDE.finditer(body)],
        "emdash": len(EMDASH.findall(body)),
        "semicolon": len(SEMICOLON.findall(body)),
        "bold_bullets": bold_bullets,
        # readability signals; these are not counted as violations
        "fk_grade": fk_grade(sents),
        "undefined_acronyms": len(undefined_acronyms(body)),
        "undefined_acronym_list": undefined_acronyms(body),
    }
    n_viol = (len(r["contrast"]) + len(r["rhetoric"]) + len(r["decor"]) + len(r["filler"])
              + len(r["ing_tail"]) + len(r["noun_hide"]) + r["emdash"] + r["semicolon"]
              + r["very_long_gt30"])
    r["violations"] = n_viol
    r["violations_per_100w"] = round(100 * n_viol / words, 2)
    r["passive_per_100w"] = round(100 * len(passive) / words, 2)
    return r


def collect(paths):
    files = []
    for p in paths:
        p = Path(p)
        files += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    return files


def main(argv):
    as_json = "--json" in argv
    paths = [a for a in argv if a != "--json"]
    out = {str(f): check(f.read_text(encoding="utf-8")) for f in collect(paths)}
    if as_json:
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return
    cols = ["words", "avg_sentence_len", "very_long_gt30", "violations_per_100w",
            "passive_per_100w", "fk_grade", "undefined_acronyms"]
    print("file".ljust(40), *[c[:12].rjust(12) for c in cols])
    for f, r in out.items():
        print(Path(f).name[:40].ljust(40), *[str(r[c]).rjust(12) for c in cols])


if __name__ == "__main__":
    main(sys.argv[1:])
