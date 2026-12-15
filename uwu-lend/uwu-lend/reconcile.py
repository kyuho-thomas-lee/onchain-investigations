"""UwU Lend 공격자 주소 ETH 잔액 대조.
Etherscan CSV 3개(Transactions, Internal, ERC-20)를 data 폴더에 두고 uwu-lend 폴더에서 실행.
들어온 ETH - 나간 ETH - 수수료 = 계산 잔액 -> Etherscan 현재 잔액과 비교."""
import csv, sys
from decimal import Decimal as D
from collections import defaultdict

A = '0x841ddf093f5188989fa1524e7b893de64b421f47'
LABEL = {
    '0x47ce0c6ed5b0ce3d3a51fdb1c52dc66a7c3c2936': 'Tornado Cash (1 ETH pool)',
    '0xf19d66e82ffe8e203b30df9e81359f8a201517ad': '6/10 공격 이익 (공격 컨트랙트)',
    '0x0935c185494cc9abee8890d01e67ddcc00b66f8c': '6/13 2차 공격 이익',
    '0x3fc91a3afd70395cd496c647d5a6cc9d4b2b7fad': '훔친 스테이블코인 -> ETH 스왑 (Uniswap Universal Router)',
}
tx = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else 'data/tx.csv')))
it = list(csv.DictReader(open(sys.argv[2] if len(sys.argv) > 2 else 'data/internal.csv')))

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

print('[들어온 ETH]')
for k, v in sorted(inflow.items(), key=lambda x: -x[1]): print(f'  {v:>14.4f}  {k}')
print('[나간 ETH]')
for k, v in sorted(outflow.items(), key=lambda x: -x[1]): print(f'  {v:>14.4f}  {k}')
ti, to = sum(inflow.values()), sum(outflow.values())
print(f'들어옴 {ti:.4f} - 나감 {to:.4f} - 수수료 {fee:.4f} = 계산 잔액 {ti-to-fee:.6f} ETH')
