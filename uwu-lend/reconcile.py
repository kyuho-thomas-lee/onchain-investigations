"""ETH balance check for an address in the UwU Lend case.
Default: attacker address, using data/tx.csv and data/internal.csv. Run from the uwu-lend folder.
Other address: python reconcile.py <tx.csv> <internal.csv or -> <address>  (use - if there are no internal txns)
ETH in - ETH out - fees = computed balance -> compare with the current Etherscan balance."""
import csv, sys
from decimal import Decimal as D
from collections import defaultdict

A = (sys.argv[3] if len(sys.argv) > 3 else '0x841ddf093f5188989fa1524e7b893de64b421f47').lower()
LABEL = {
    '0x47ce0c6ed5b0ce3d3a51fdb1c52dc66a7c3c2936': 'Tornado Cash (1 ETH pool)',
    '0xf19d66e82ffe8e203b30df9e81359f8a201517ad': '6/10 attack profit (attack contract)',
    '0x0935c185494cc9abee8890d01e67ddcc00b66f8c': '6/13 second attack profit',
    '0x3fc91a3afd70395cd496c647d5a6cc9d4b2b7fad': 'Stolen stablecoins swapped to ETH (Uniswap Universal Router)',
}
tx = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else 'data/tx.csv')))
ip = sys.argv[2] if len(sys.argv) > 2 else 'data/internal.csv'
it = [] if ip == '-' else list(csv.DictReader(open(ip)))

inflow, outflow, fee = defaultdict(D), defaultdict(D), D(0)
for r in tx:
    if D(r['Value_IN(ETH)']) > 0:
        inflow[LABEL.get(r['From'], r['From'])] += D(r['Value_IN(ETH)'])
    if D(r['Value_OUT(ETH)']) > 0:
        outflow[r['To']] += D(r['Value_OUT(ETH)'])
    if r['From'].lower() == A:
        fee += D(r['TxnFee(ETH)'])
for r in it:
    if D(r['Value_IN(ETH)']) > 0:
        inflow[LABEL.get(r['From'], r['From'])] += D(r['Value_IN(ETH)'])

print('[ETH in]')
for k, v in sorted(inflow.items(), key=lambda x: -x[1]): print(f'  {v:>14.4f}  {k}')
print('[ETH out]')
for k, v in sorted(outflow.items(), key=lambda x: -x[1]): print(f'  {v:>14.4f}  {k}')
ti, to = sum(inflow.values()), sum(outflow.values())
print(f'in {ti:.4f} - out {to:.4f} - fees {fee:.4f} = computed balance {ti-to-fee:.6f} ETH')
