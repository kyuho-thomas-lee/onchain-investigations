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
| 2026-12-15 | Found the three 6/10 attack transactions and traced the attacker's first-hop outflows (`uwu-lend/first_hop.csv`). Balance check script matches the Etherscan balance |
| 2026-12-16 | Traced hops 2-3 from the three receiving wallets (`uwu-lend/trace_hop2_hop3.csv`, 99 transfers). 6,353 of 6,359.89 ETH ended in Tornado Cash Router (0xd90e2f925da726b50c4ed8d0fb90ad053324f31b), part of it after waiting 2-4 months in new wallets. Computed balances match Etherscan for all 5 wallets |
