# One request through Telegraph's MCP server

I wanted to see whether the kind of mistake Nemi tests for appears in real use. So I asked the live network a question whose answer I could check.

| | |
|---|---|
| When | 24 December 2026, 13:17 UTC |
| Client | Claude Code 2.1.239 |
| Server | Telegraph's official MCP server, `@telegraphprotocol/telegraph-protocol-mcp` 2.4.4, tool `telegraph_ask` |
| Network | Telegraph testnet (Ethereum Sepolia), paid in test USDC |

**Question:** What was the most recent 10-Q Microsoft (CIK 789019) had filed on SEC EDGAR as of 24 December 2026? Give the filing date and accession number.

**Answer:** Filed 28 October 2026, accession number 0001193125-26-436133. The miner was TxLens (id 6121), for the task type `REGULATORY_FILING_MONITOR_GENERAL`.

**Check:** I looked at SEC EDGAR directly at the same time. The date and the accession number both match.

## Cost and receipts

| Miner | Test USDC | Receipt |
|---|---|---|
| txlens | 0.01 | `0xb9ad0195b1a02cd04aec04dd53510780af1653afdd1c8938db34b2a767cad1af` |
| praman-compliance-miner | 0.01 | `0x958bca9b7c4b2fe3d9d8b7ac362ce6af363e3fbe651d440cd96c5f45fb4e18cf` |
| praman-compliance-miner | 0.01 | `0x10e1cc80cc9abda747041cd1fbd072b433bfa839cfffbb2a16d8b1ad973e873f` |

## What it showed

The final answer was right, but two of the lookups behind it missed the October filing. One returned a filing from January 2025, and the other searched the wrong month. The final answer set both aside.

An out-of-date filing is the mistake my "latest filing" questions test for. This is one request, so I can't say how common it is. This question is not in the evaluation pool.
