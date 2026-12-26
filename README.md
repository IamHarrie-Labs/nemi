# Nemi: evaluation pool material

Nemi (short for near miss) is a set of test questions for Telegraph's evaluation pool, made for Hackathon Season II Part 2. In each one the wrong answer looks reasonable.

**I claim 7,311 questions in 48 topics.** About 10,400 of my questions have passed. I left out the ones that break a rule below.

## Check it yourself

You need Node 18 or newer. There is nothing to install and no key.

```
node check.mjs
```

It reads every record from my two wallets and looks up each claimed question. On 26 December 2026 it printed:

```
Records from both wallets: 11989. Passed: 10388
Claimed questions that count now: 7311 of 7311, in 48 task types
Claimed questions with the same provenance class on record: 7311 of 7311
Claimed twice: 0. Sent before 17 December 2026: 0
```

The first line can move, because Telegraph is still reading some questions.

## What I left out

| Reason | Left out |
|---|---|
| Topic where the right answer can be guessed without reading the question | 1,197 |
| More than 25 questions with the same wording, once names, numbers, dates and quoted text are removed | 1,283 |
| The same record already has a question in that topic | 3 |
| Not live yet when I counted | 594 |

A topic of 30 or more questions is dropped if the right answer can be picked at least 85% of the time by a small model trained only on the answers, or by always taking the shorter or longer one. Once a topic fails, it stays out. That removed altered text, AI summaries, similarity, dependency checks and finished-work checks. Which 25 stay is decided by record hash. No rule looks at a result from Telegraph's scorer.

## Can a simple trick find the right answer?

50% means the trick does not help.

| Trick | Right |
|---|---|
| A small model trained only on the answers | 55.1% |
| Always take the longer answer | 51.0% |
| Take the answer that shares more words with the reference | 72.2% |

Word matching is the main weakness. `BASELINES.csv` has all three for every topic, including the ones that do badly. Small topics give unreliable percentages.

## Files

- `CLAIMED.csv`: topic, wallet, record hash, provenance class and source for each claimed question
- `BASELINES.csv`: the three tests above, by topic
- `check.mjs`: the check

The questions and answers are not here, because the pool uses them as hidden tests.
