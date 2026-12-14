# On-chain Investigations

Tracing stolen funds from public crypto hacks, step by step, using free on-chain tools.

## Case 1: UwU Lend exploit (in progress)

- Date: 2024-06-10
- Chain: Ethereum
- Loss: about $19.4M (DeFiLlama)
- Attack type: oracle price manipulation
- Attacker address: `0x841dDf093f5188989fA1524e7B893de64B421f47`
- Source: [SlowMist analysis] https://slowmist.medium.com/analysis-of-the-uwu-lend-hack-9502b2c06dbe

## Tools

| Tool | Use |
|---|---|
| Etherscan | Transaction history |
| Phalcon | Reading the attack transaction |
| MetaSleuth | Fund flow graph |
| Breadcrumbs | Address summary |
| Arkham | Address labels |

## Progress log

| Date | What I did |
|---|---|
| 2026-12-10 | Picked 5 candidate cases (2024–2025, EVM, $1M–$50M, post-mortem available) |
| 2026-12-13 | Chose UwU Lend as Case 1 |
| 2026-12-14 | Set up this README |
