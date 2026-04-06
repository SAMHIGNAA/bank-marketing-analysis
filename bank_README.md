# Bank Marketing Campaign Analysis

Exploratory Data Analysis on a telemarketing campaign by Bank of Corporate to identify target customers for term deposit subscriptions.

## Problem Statement
Bank of Corporate wants to identify which existing customers are most likely to subscribe to a term deposit, and what factors drive successful conversion.

## Dataset
- 45,211 customer records
- 23 variables including age, job, balance, contact frequency, campaign outcome
- Target variable: `response` (1 = subscribed, 0 = did not subscribe)
- Overall conversion rate: **11.7%**

## Project Structure
```
bank-marketing-analysis/
├── data/
│   └── bank_marketing.csv
├── output/
│   └── bank_insights.png
├── analysis.py
└── README.md
```

## Key Findings

| Factor | Best Segment | Conversion Rate |
|--------|-------------|----------------|
| Age Group | 70+ customers | 42%+ |
| Job Type | Students & Retired | 28–23% |
| Balance | Very High (>10K) | 16.3% |
| Contacts | 1 contact only | Highest |

- **Students and retired customers** convert at 2–3x the average rate
- Customers with **higher account balances** (>10K) are significantly more likely to subscribe
- **First contact** has the highest conversion — repeated contacts drop rate sharply
- Overall campaign conversion: 11.7% (39,922 did not subscribe)

## Recommendations
1. Prioritise **retired and student** segments in future campaigns
2. Focus on customers with **balance above 5,000**
3. Limit contact attempts to **1–2 times** per customer
4. Age groups **60+** show significantly higher conversion rates

## Visual Output
![Bank Marketing Insights](output/bank_insights.png)

## How to Run
```bash
pip install pandas matplotlib
python analysis.py
```

## Tools Used
| Tool | Purpose |
|------|---------|
| Python | Core scripting |
| Pandas | Data processing and EDA |
| Matplotlib | Visualisation |

## Author
T V L N Samhigna — M.Sc Business Analytics
