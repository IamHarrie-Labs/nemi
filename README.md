# Nemi: evaluation pool material

Nemi (short for near miss) is a set of test questions for Telegraph's evaluation pool, made for Hackathon Season II Part 2. In each one the wrong answer looks reasonable.

**I claim 7,899 questions in 48 topics.** The 4,144 hardest to shortcut are in their own list, `STRONGEST.csv`. 10,388 of my questions have passed. I left out the ones that break a rule below.

## Check it yourself

You need Node 18 or newer. There is nothing to install and no key.

```
node check.mjs
```

It reads every record from my two wallets and looks up each claimed question. On 28 December 2026 it printed:

```
Records from both wallets: 11989. Passed: 10388
Claimed questions that count now: 7899 of 7899, in 48 task types
Claimed questions with the same provenance class on record: 7899 of 7899
Claimed twice: 0. Sent before 17 December 2026: 0
```

The first line can move, because Telegraph is still reading some questions.

## Full recheck, 28 December

I downloaded the sources again and compared every claimed answer in ten topics.

| Topic | Matched |
|---|---|
| Vulnerability order (NVD, EPSS, CISA) | 1,384 of 1,384 |
| Company figures (SEC) | 1,370 of 1,370 |
| Translation (Tatoeba) | 1,368 of 1,369 |
| Company filings (SEC) | 599 of 599 |
| Game results (NHL, OpenLigaDB) | 559 of 559 |
| Recall passages (FDA) | 417 of 417 |
| Names and dates in recalls (FDA) | 233 of 233 |
| Unemployment (World Bank) | 203 of 203 |
| Power prices (Energi Data Service) | 87 of 87 |
| Weather (NOAA) | 59 of 59 |

The missing translation is correct, but its French reference is no longer in the public export. All 210 claimed code, code review and contract questions were run again and held.

SEC's data feed holds net income in thousands or millions for a few companies where dollars are expected. Six questions had used those figures, so I removed them.

## What I left out

| Reason | Left out |
|---|---|
| Topic where the right answer can be guessed without reading the question | 1,197 |
| More than 25 questions with the same wording, once names, numbers, dates and quoted text are removed | 1,281 |
| The same record already has a question in that topic | 3 |
| The source figure was misscaled, found in the full recheck | 6 |
| The wrong answer was not believable, found in the full recheck | 2 |

A topic of 30 or more questions is dropped if the right answer can be picked at least 85% of the time by a small model trained only on the answers, or by always taking the shorter or longer one. Once a topic fails, it stays out. That removed altered text, AI summaries, similarity, dependency checks and finished-work checks. Which 25 stay is decided by record hash. No rule looks at a result from Telegraph's scorer.

## Can a simple trick find the right answer?

50% means the trick does not help.

| Trick | Right |
|---|---|
| A small model trained only on the answers | 54.4% |
| Always take the longer answer | 50.9% |
| Take the answer that shares more words with the reference | 70.6% |

Word matching is the main weakness. `STRONGEST.csv` holds the 4,144 questions, in 38 topics, where it picks the wrong answer or ties. 4,087 of those carry a public source. `BASELINES.csv` has all three for every topic, including the ones that do badly. Small topics give unreliable percentages.

## Files

- `CLAIMED.csv`: topic, wallet, record hash, provenance class and source for each claimed question
- `STRONGEST.csv`: the claimed questions where word matching fails or ties
- `BASELINES.csv`: the three tests above, by topic
- `check.mjs`: the check

The questions and answers are not here, because the pool uses them as hidden tests.
