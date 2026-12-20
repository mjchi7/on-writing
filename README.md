# Plain-writing prompt and eval kit

`PROMPT.md` is a system prompt that makes Claude write plain text that people find easy to read. The eval in this folder measures whether the prompt works. You can run the eval again after each change to the prompt.

## How to use the prompt

Paste `PROMPT.md` into a system prompt, a Claude Project's instructions, or your claude.ai preferences. The prompt is about 1,500 words. If you need a shorter version, cut the examples first and keep the rules. After any cut, run the eval again.

## Results so far

Three versions of the prompt were tested against a baseline with no style prompt. In rounds 1 to 3, each version wrote answers to the same 24 requests. Versions v2 and v3 also answered 8 held-out requests that were not used to tune the prompt.

| Version | Rubric score (1 to 5) | Rule hits per 100 words | Blind A/B reader vs. baseline |
|---|---|---|---|
| Baseline (no prompt) | 4.1 to 4.2 | 0.70 | n/a |
| v1: your seven rules plus plain-language rules | 4.73 to 4.83 | 0.05 | not tested |
| v2: v1 plus a rule against choppy text | 4.83 to 4.86 | 0.08 | baseline won, 17 to 14 |
| v3: v2 plus rules for depth, examples, and persuasive text | 4.82 to 4.86 | 0.08 | v3 won, 23 to 9 |
| v4: v3 plus a rule to explain each term at first use (round 5) | 4.75 (8 scores) | 0.08 | v4 won, 29 to 19 (v3 won 37 to 11 with the same judge) |

The results show three things:

1. The rules work. All versions cut metaphors, rhetoric, empty contrasts, and long sentences by about 90%.
2. Rules alone made the text worse to read. v1 was choppy and stiff. v2 was plain but thin: a blind reader preferred the baseline, because the baseline had more examples, code, and caveats.
3. v3 fixed the depth problem. It tells Claude that plain text must keep the same depth as expert text. A blind reader then preferred v3 in 23 of 32 cases.

### Round 4: concept explanations and a cold reader

Round 4 added 16 requests that ask Claude to explain a concept: 12 in `cases.jsonl` and 4 in `holdout.jsonl`. The topics include password hashes, p-values, vaccines, bond prices, and Bloom filters. The grader also changed in three ways:

- **Cold reader.** The judge now reads each text as an intelligent adult who has no background in the topic and has not seen any earlier conversation. The judge knows only what the request says about the person who asked. The judge must not use its own knowledge to fill a gap.
- **D8, easy to follow.** A new rubric score counts "stuck points": places where the cold reader must stop, reread, or guess. Examples are a term that the text uses before it explains it, a skipped step, and ideas in the wrong order. The judge also writes a short "teach-back" of the main idea, with only what the text taught it.
- **Code signals.** `check.py` now reports the Flesch-Kincaid grade level and the number of acronyms that the text never explains. These numbers are not counted as rule hits.

The A/B reader also became a cold reader and now ranks "easy to follow" first. Round 4 compared v3 (`PROMPT.md`) with the baseline on all 48 requests.

| Measure | Baseline | v3 |
|---|---|---|
| Blind A/B wins, all 48 requests | 5 (1 tie) | 42 |
| Blind A/B wins, 23 concept explanations | 1 | 22 |
| A/B "easier to follow", all 48 requests | 1 (11 the same) | 36 |
| D8 easy to follow, concept explanations (1 to 5) | 3.09 | 3.78 |
| Stuck points per answer, concept explanations | 4.9 | 2.7 |
| Rubric mean, D1 to D8, all requests | 4.12 | 4.70 |
| Flesch-Kincaid grade level | 9.0 | 6.8 |
| Rule hits per 100 words | 0.70 | 0.06 |

What round 4 shows:

1. A cold reader prefers v3 more strongly than the earlier reader did (42 to 5, against 23 to 9 in round 3). Part of this change comes from the new judge prompt, so do not compare the two numbers directly.
2. The baseline is hardest to follow when it explains a concept: almost 5 stuck points per answer. v3 cuts this by about 45%.
3. v3 still uses terms that it does not explain. This is now its main weak spot. Examples: "stack" and "heap" in the process-and-thread answer, "DNS" and "TCP" in the CDN answer, "strike price" and "premium" in the options answer, and "offset" in the Kafka answer.
4. The cold reader is strict on purpose. For a request such as the Kafka question, the person who asks probably knows what a topic is, but the cold reader does not. So D8 can mark a text down for a term that the real reader knows. Use D8 to find gaps, and use your own judgment about which gaps matter for your readers.

The baseline won 5 cases: two "inspiring" or "catchy" requests, one customer email, one rewrite where the baseline used fewer technical terms, and the idempotency-key explanation, where the baseline gave more code.

### Round 5: explain each term, and an audience for each case

Round 4 showed that v3 often used terms that it did not explain. Round 5 tested two changes:

- **Prompt v4** (`prompt/plain_writing_v4.md`) adds a section "Explain each term at first use". It tells Claude to decide from the request what the reader knows, to explain each term or acronym that the reader may not know, to explain terms in order, and to leave out terms that the answer does not need.
- **An `audience` field for each case.** Each case in `eval/` now says who reads the text and what they already know. Only the judges see this field, as a READER line. The writer sees only the request, as in real use, so the writer must guess the reader from the request. The judges do not count a term as a stuck point when the reader knows it. They also count too many definitions of known terms as a problem, because the definitions slow the reader down.

All three versions were judged again with the audience-aware judges.

| Measure | Baseline | v3 | v4 |
|---|---|---|---|
| D8 easy to follow, concept explanations | 2.78 | 3.65 | 3.96 |
| Stuck points per answer, concept explanations | 5.4 | 2.7 | 1.7 |
| Rubric mean, D1 to D8, all requests | 4.01 | 4.75 | 4.75 |
| Words per answer | 396 | 423 | 496 |
| Rule hits per 100 words | 0.70 | 0.06 | 0.08 |

Blind A/B results, 48 pairs each:

| Pair | All 48 | 23 concept explanations | 25 other requests |
|---|---|---|---|
| v3 against baseline | v3 37, baseline 11 | v3 22, baseline 1 | v3 15, baseline 10 |
| v4 against baseline | v4 29, baseline 19 | v4 20, baseline 3 | v4 9, baseline 16 |
| v4 against v3 | v4 30, v3 18 | v4 16, v3 7 | v4 14, v3 11 |

What round 5 shows:

1. The new rule works for concept explanations. Stuck points fell from 2.7 to 1.7 per answer, and v4 beat v3 in 16 of 23 explanations.
2. The new rule also makes Claude define terms that an expert reader already knows. For example, v4 defined Kafka topics and partitions for a Kafka user, containers for an engineer who uses Kubernetes, and "technical debt" for an engineering manager. The A/B reader marked these answers down. As a result, v4 lost to the baseline on the 25 requests that are not concept explanations (9 to 16).
3. v4 is about 17% longer than v3, mostly because of the definitions.
4. The two results disagree. v4 beats v3 when the reader compares them directly, but v3 beats the baseline by more than v4 does. So `PROMPT.md` stays on v3 for now.

The next step is a v5 that keeps the rule but limits it. One option: treat each term that the request uses as known, and define terms only when the request asks to explain a concept or shows that the reader is new to the topic.

v3 still loses in some cases. A reader preferred the baseline for "inspiring" or "catchy" text, for some emails where the baseline sounded warmer, and for one-paragraph summaries.

## Limits of these results

- Helper Claude agents wrote and graded the answers. These agents run inside Claude Code, so their baseline style is not the same as claude.ai. For example, the baseline used no em dashes.
- A Claude model was the judge. A Claude judge may prefer Claude's habits. Your own reading of the samples in `results/gen/` is the best test.
- Each version has one sample per request. Differences smaller than about 0.1 on the rubric score are noise.

## Files

| Path | What it is |
|---|---|
| `PROMPT.md` | The current prompt (same as `prompt/plain_writing_v3.md`). v4 is in `prompt/` but is not the default yet |
| `prompt/` | All versions, so you can compare them |
| `eval/cases.jsonl` | 36 requests used to tune the prompt (17 ask to explain a concept). Each has an `audience` field that only the judges see |
| `eval/holdout.jsonl` | 12 requests kept apart to check for overfitting (6 ask to explain a concept) |
| `grader/check.py` | Rule checker in code. It counts contrasts, rhetorical questions, decorative words, long sentences, passive voice, and more. It also reports the reading grade level and acronyms that the text does not explain |
| `grader/judge_rubric.md` | Rubric for a model judge: eight scores from 1 to 5, read as a cold reader, with stuck points and a teach-back |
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

- Write v5: limit the term rule from v4 so that Claude does not define terms that the request already uses. Check that v5 keeps v4's gain on concept explanations and wins back the other requests.
- v4 used more [placeholders] in emails and posts. A reader found them hard to use. Check whether the placeholder rule needs a limit too.

- Add 10 to 20 new requests from your real use, such as Slack replies, design reviews, and trading notes.
- Add a rule against short punchlines, such as "The cost is real."
- Test whether the persuasive-text rule should allow more warmth.
