# Plain-writing prompt and eval kit

`PROMPT.md` is a system prompt that makes Claude write plain text that people find easy to read. The eval in this folder measures whether the prompt works. You can run the eval again after each change to the prompt.

## How to use the prompt

Paste `PROMPT.md` into a system prompt, a Claude Project's instructions, or your claude.ai preferences. The prompt is about 1,500 words. If you need a shorter version, cut the examples first and keep the rules. After any cut, run the eval again.

## Results so far

Three versions of the prompt were tested against a baseline with no style prompt. Each version wrote answers to the same 24 requests. Versions v2 and v3 also answered 8 held-out requests that were not used to tune the prompt.

| Version | Rubric score (1 to 5) | Rule hits per 100 words | Blind A/B reader vs. baseline |
|---|---|---|---|
| Baseline (no prompt) | 4.1 to 4.2 | 0.70 | n/a |
| v1: your seven rules plus plain-language rules | 4.73 to 4.83 | 0.05 | not tested |
| v2: v1 plus a rule against choppy text | 4.83 to 4.86 | 0.08 | baseline won, 17 to 14 |
| v3: v2 plus rules for depth, examples, and persuasive text | 4.82 to 4.86 | 0.08 | v3 won, 23 to 9 |

The results show three things:

1. The rules work. All versions cut metaphors, rhetoric, empty contrasts, and long sentences by about 90%.
2. Rules alone made the text worse to read. v1 was choppy and stiff. v2 was plain but thin: a blind reader preferred the baseline, because the baseline had more examples, code, and caveats.
3. v3 fixed the depth problem. It tells Claude that plain text must keep the same depth as expert text. A blind reader then preferred v3 in 23 of 32 cases.

v3 still loses in some cases. A reader preferred the baseline for "inspiring" or "catchy" text, for some emails where the baseline sounded warmer, and for one-paragraph summaries.

## Limits of these results

- Helper Claude agents wrote and graded the answers. These agents run inside Claude Code, so their baseline style is not the same as claude.ai. For example, the baseline used no em dashes.
- A Claude model was the judge. A Claude judge may prefer Claude's habits. Your own reading of the samples in `results/gen/` is the best test.
- Each version has one sample per request. Differences smaller than about 0.1 on the rubric score are noise.

## Files

| Path | What it is |
|---|---|
| `PROMPT.md` | The current prompt (same as `prompt/plain_writing_v3.md`) |
| `prompt/` | All versions, so you can compare them |
| `eval/cases.jsonl` | 24 requests used to tune the prompt |
| `eval/holdout.jsonl` | 8 requests kept apart to check for overfitting |
| `grader/check.py` | Rule checker in code. It counts contrasts, rhetorical questions, decorative words, long sentences, passive voice, and more |
| `grader/judge_rubric.md` | Rubric for a model judge: seven scores from 1 to 5 |
| `run_eval.py` | Runner for the Claude API: generate, check, judge, pairwise |
| `results/gen/` | All answers, by version |
| `results/raw/` | Judge outputs and the keys that map blind ids to versions |

## How to run the eval

```bash
pip install anthropic
ant auth login            # or: export ANTHROPIC_API_KEY=...
cd plain-writing-eval
python3 run_eval.py generate --cond base
python3 run_eval.py generate --cond v4 --prompt prompt/plain_writing_v4.md
python3 run_eval.py check --cond base --cond v4
python3 run_eval.py judge --cond base --cond v4
python3 run_eval.py pairwise --a base --b v4
```

The rule checker needs no API access:

```bash
python3 grader/check.py --json some_answer.md
```

## How to improve the prompt

1. Copy the current prompt to a new version file and make one change.
2. Generate answers for the new version and for the baseline.
3. Look at the pairwise result first. The rubric score is close to its maximum, so it no longer shows small gains.
4. Read the losing cases and the judge's reasons. Change the prompt only for problems that occur in more than one case.
5. Check the held-out cases, so that a change does not only fit the 24 tuning cases.

Ideas for the next round:

- Add 10 to 20 new requests from your real use, such as Slack replies, design reviews, and trading notes.
- Add a rule against short punchlines, such as "The cost is real."
- Test whether the persuasive-text rule should allow more warmth.
