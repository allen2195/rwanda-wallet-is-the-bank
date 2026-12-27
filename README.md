# Project 8: In Rwanda, the wallet is the bank

Question: Rwanda reached 92% formal financial inclusion in 2024. Did banks drive it, or phones?

Limit first: these are survey shares of adults, not transaction counts or market share. A person can be both banked and a wallet holder, so the shares overlap.

## Findings
- Registered mobile money wallet: 60% of adults in 2020 to 77% in 2024, up 17 points.
- Banked: 22% in 2020 and 22% in 2024. No change.
- So wallet holders outnumber banked adults 3.5 to 1, a 55 point gap.
- Formal financial inclusion rose 77% to 92%, while the banked share stayed flat. The growth came from non-bank products, mainly mobile money.
- Use got more frequent, not just wider: daily mobile money use rose 4% to 19%, almost five times higher. Weekly use rose 13% to 21%.
- Digital financial services use rose 30% to 73%, up 43 points, the largest jump in the set.

![Rwanda FinScope 2020 vs 2024](charts/rwanda_wallet_vs_bank.png)

## So what
For a bank, fintech or retailer entering Rwanda, the phone wallet is the main account to design for, not the branch account. Distribution, agent liquidity and daily use cases matter more than account opening. The next growth question is not access, at 96% included, it is depth: credit, savings and insurance on top of the wallet.

## Data and method
Source: Rwanda FinScope Survey 2024, National Institute of Statistics of Rwanda and Access to Finance Rwanda, checked 27 December 2026.
- https://statistics.gov.rw/statistical-publications/business-establishment-finance-trade/finscope-survey-2024
- https://afr.rw/96-of-rwandans-are-financially-included-finscope-survey-2024/

`data/finscope_rwanda.csv` holds the transcribed 2020 and 2024 shares. `analysis.py` computes changes, the wallet to banked ratio and the chart, and writes `data/summary.json`.

Tools: Python, matplotlib.
