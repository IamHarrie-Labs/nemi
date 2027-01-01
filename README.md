# Nemi: evaluation pool material

How do we know when a scorer can be trusted? One way is to show it two answers, one right and one slightly wrong, and see which it prefers. Nemi (short for near miss) is a set of such questions for Telegraph's evaluation pool, made for Hackathon Season II Part 2. In each one the wrong answer looks reasonable.

**I claim 17,250 questions in 66 topics.** 19,791 of my questions have passed Telegraph's checks. I left out the ones that break a rule below. In 10,236 of the claimed questions, matching words with the reference does not find the right answer. Those are listed in `STRONGEST.csv`.

## Check it yourself

You need Node 18 or newer. There is nothing to install and no key.

```
node check.mjs
```

It reads every record from my two wallets and looks up each claimed question. On 1 January 2027 it printed:

```
Records from both wallets: 22627. Passed: 19793
Claimed questions that count now: 17250 of 17250, in 66 task types
Claimed questions with the same provenance class on record: 17250 of 17250
Claimed twice: 0. Sent before 17 December 2026: 0
```

The first line can move, because Telegraph still reads some questions after they arrive.

## Where to find each judging point

| Judging point | Section | File |
|---|---|---|
| Measurement validity | 1. Are the answers right? | `SOURCES.csv` |
| Resistance to manipulation | 2. Can a simple trick find the answer? | `BASELINES.csv`, `STRONGEST.csv`, `baseline.py` |
| Repeatability | Check it yourself, and 1 | `check.mjs`, `BATCHES.csv` |
| Useful coverage | 4. What does it cover? | `INVENTORY.csv`, `MISSIONS.csv` |
| Documentation | This page | `MCP.md` |

## 1. Are the answers right?

I could have made mistakes, so I checked in more than one way.

**Sources downloaded again.** On 28 December I fetched the sources a second time and compared the claimed answers in ten topics.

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

The missing translation is correct, but its French reference is no longer in the public export.

**Questions added earlier on 29 December.** These need several steps, such as ranking three companies or applying a patch policy. Before upload I checked them against a second record and worked every answer out again with separate code.

| Check | Result |
|---|---|
| Every answer solved again by a second program | All uploaded answers agreed |
| Company figures against each company's own SEC record | 342 of 2,210 drafts dropped: 249 used a figure that was later restated, 93 used one not in that record |
| Exploit scores against FIRST's own service | 3,170 of 3,170 |
| Hockey results against a second NHL feed | 340 of 340 |
| Football results against openfootball | 797 matched. 7 differed and 166 had no second record, so I dropped those 173 |

**Questions sent on 29 and 30 December.** These cover recalls, football, sentence similarity, translation and names in a text. Separate code solved every answer that can be worked out, and all of them agreed. For football I compared scores with openfootball: 494 drafts differed or had no second record there, so I dropped them.

In the 29 December set, the second program first disagreed on 12 drafts. Eleven had a misprinted vulnerability number, which I corrected. The other was removed.

**Questions sent on 31 December.** Most are code tasks: each right program passed its tests and each wrong one failed. The rest cover credit scores, email records, service levels, fares, carriers and message labels. Separate code solved those 248 drafts again and agreed on every one.

**Questions sent on 1 January.** These add topics I did not cover before. They ask about test runs, code patches, sealed documents, copied text, payment and signup risk, late shipments, comment rules and the tone of a review. I applied every patch and ran its tests. Separate code solved the calculated answers again and agreed on all of them. I labelled the 8 tone questions by hand, so those rest on my own reading.

I also tried purchase orders, shop orders, sensors, suppliers, delivery slots, loans, shipping prices, data centres and uptime. Most of those were turned down because Telegraph expects a live lookup there, so I stopped after a small test. The claim holds only the few that passed.

**Programs run.** All 731 claimed code, code review, patch and contract questions have been run, and the right answers held.

## 2. Can a simple trick find the answer?

A good question should not be answerable without understanding it. I tried three tricks on all 17,250 claimed questions. A score of 50% means the trick does not help.

| Trick | Right |
|---|---|
| A small model trained only on the answers | 54.0% |
| Always take the longer answer | 50.3% |
| Take the answer that shares more words with the reference | 66.4% |

Word matching is the main weakness. It reaches 88.4% on company filings, and about 100% on spelling and on names in a text, where the right answer has to repeat the reference. It fails or ties on 10,236 questions in 53 topics, and 9,888 of those carry a public source. `BASELINES.csv` has all three results for every topic, including the ones that do badly. Small topics give unreliable percentages.

**What I left out**

| Reason | Left out |
|---|---|
| Topic where the right answer can be guessed without reading the question | 775 |
| More than 25 questions with the same wording, once names, numbers, dates and quoted text are removed | 1,478 |
| The same record already has a question in that topic | 24 |
| The wrong answer names its own mistake, so the wording gives it away | 255 |
| The source figure was misscaled | 6 |
| The wrong answer was not believable | 2 |

A topic of 30 or more questions is dropped if the right answer can be picked at least 85% of the time by a small model trained only on the answers, or by always taking the shorter or longer one. That removed altered text, AI summaries and finished-work checks. Dependency checks failed on 25 December and have been close to the line since, so I keep them out too.

Similarity failed this test before and was out of my earlier claim. When I looked for the reason, I found that many wrong answers named their own mistake. I removed those 255 questions, wrote new ones in which both answers have the same form, and measured again. Guessing from the answers alone now works 67.6% of the time, so the topic is back. That is still higher than I would like. Which 25 stay is decided by record hash. No rule looks at a result from Telegraph's scorer.

## 3. Do the questions challenge a scorer?

Only partly, so far. On 200 questions drawn at random from my 30 December claim of 16,167, Telegraph's shared foundation scorer with no adapter preferred the right answer 175 times. Most of the set is therefore easy for it. The hardest large topics in that draw were passage questions (34 of 43) and vulnerability order (19 of 26).

Code is harder for it. Across three earlier tests of 316 code-writing pairs, it failed to prefer the working program 104 times. I think this happens because it reads the code without running it, though I haven't tested that explanation.

## 4. What does it cover?

17,250 claimed questions in 66 topics, from 23 kinds of public record and from tasks I wrote myself.

| State of my 22,627 records | Records |
|---|---|
| Passed | 19,791 |
| Held for review | 2,332 |
| Held because one topic received too many | 335 |
| Rejected | 169 |

Each of Telegraph's 18 mission briefs names the topics it needs. 14,580 claimed questions belong to at least one. A question can serve several missions, so the rows add up to more than the claim.

| Mission | Topics | Claimed questions | Word matching fails or ties |
|---|---|---|---|
| [1 Exchange](https://github.com/telegraphprotocol/bounties/issues/189) | 7 | 211 | 46 |
| [2 Stablecoin](https://github.com/telegraphprotocol/bounties/issues/190) | 9 | 776 | 109 |
| [3 Institutional Markets](https://github.com/telegraphprotocol/bounties/issues/191) | 9 | 7,696 | 5,136 |
| [4 Legal](https://github.com/telegraphprotocol/bounties/issues/192) | 11 | 7,222 | 3,648 |
| [5 Conflict Intelligence](https://github.com/telegraphprotocol/bounties/issues/193) | 4 | 312 | 188 |
| [6 Resources & Agriculture](https://github.com/telegraphprotocol/bounties/issues/194) | 6 | 363 | 149 |
| [7 Consumer Platform](https://github.com/telegraphprotocol/bounties/issues/195) | 4 | 5,829 | 3,363 |
| [8 Commodities](https://github.com/telegraphprotocol/bounties/issues/196) | 6 | 338 | 179 |
| [9 Personal Agent](https://github.com/telegraphprotocol/bounties/issues/197) | 5 | 6,503 | 3,445 |
| [10 Model Economy](https://github.com/telegraphprotocol/bounties/issues/198) | 7 | 6,945 | 5,265 |
| [11 Autonomous Systems](https://github.com/telegraphprotocol/bounties/issues/199) | 6 | 4,098 | 2,858 |
| [12 Mining & Power](https://github.com/telegraphprotocol/bounties/issues/200) | 11 | 3,384 | 2,233 |
| [13 Asset Management](https://github.com/telegraphprotocol/bounties/issues/201) | 8 | 886 | 289 |
| [14 Web3 Native & DeFi](https://github.com/telegraphprotocol/bounties/issues/202) | 7 | 2,405 | 2,334 |
| [15 Consumer Automation](https://github.com/telegraphprotocol/bounties/issues/203) | 5 | 96 | 39 |
| [16 Business & Commerce](https://github.com/telegraphprotocol/bounties/issues/266) | 16 | 1,244 | 305 |
| [17 Healthcare & Life Sciences](https://github.com/telegraphprotocol/bounties/issues/267) | 5 | 4,558 | 2,857 |
| [18 Science & Engineering](https://github.com/telegraphprotocol/bounties/issues/268) | 10 | 4,913 | 2,984 |

`MISSIONS.csv` lists the topics behind each row.

## 5. One request through Telegraph

I also wanted to see how this looks in practice. On 24 December I asked Telegraph, through its MCP server, for Microsoft's latest quarterly report. The answer was correct and cost 0.03 test USDC. Two of the lookups behind it had missed that report. This is a single case, so it says little about how often that happens. `MCP.md` has the details and receipts.

## Known limits

- Coverage is uneven. The three largest topics hold 53% of the claim, and 19 topics have fewer than 15 questions. Missions 15, 1 and 5 have the fewest.
- I wrote the wrong answers by changing a detail. They may differ from the mistakes real miners make.
- Many questions follow templates over public records, and some records appear in more than one topic.
- I ran the checks myself, with an AI assistant.
- Terms are not clearly open for two sources: NHL (756 questions) and DefiLlama (184). `SOURCES.csv` gives the terms I found for each source.
- Company figures can be restated after a question is written. Exploit scores are those of 20 or 28 December 2026 and will move.
- Everything ran on Telegraph's test network.

## Files

- `CLAIMED.csv`: topic, wallet, record hash, provenance class and source for each claimed question
- `STRONGEST.csv`: the claimed questions where word matching fails or ties
- `INVENTORY.csv`: claimed, passed, held and rejected questions for each topic
- `BATCHES.csv`: all 2,798 batches with time and size. Batches from the 0xce7c wallet also have the SHA-256 of the file. For the 0xd1cf wallet I grouped records by the minute they arrived. The numbers are mine, because Telegraph does not issue any
- `SOURCES.csv`: each source, its terms and how many claimed questions use it
- `MISSIONS.csv`: the 18 missions and their topics
- `BASELINES.csv`: the three tests above, by topic
- `baseline.py`: the script for those tests, for any file in the pool's format
- `check.mjs`: the check
- `MCP.md`: the request through Telegraph

The questions and answers are not here, because the pool uses them as hidden tests.

Football data from OpenLigaDB (www.openligadb.de), licensed under ODbL 1.0. Sentences from Tatoeba, CC BY 2.0 FR. Power prices: Energinet (www.energidataservice.dk). Exploit scores: EPSS, by FIRST. World Bank and Open-Meteo data, CC BY 4.0.
