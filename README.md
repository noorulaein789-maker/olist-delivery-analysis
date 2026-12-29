# The Cost of a Late Delivery

**Question:** How much do late deliveries hurt customer ratings, and what should be fixed first?

**Answer:** Late orders average 2.27 stars against 4.29 for on-time orders. Fix the SP to RJ route first.

![Dashboard](dashboard.png)

## Key findings
- 6.77% of 96,470 delivered orders arrived after the estimated date.
- After controlling for item count, seller count, price, freight and customer state, late orders scored 2.02 stars lower (95% CI: 1.98 to 2.06).
- Late orders spent about 28 days in transit, against 8 for on-time orders.
- SP to RJ had about 602 more late orders than expected at the average rate.
- The late rate peaked at about 19% for orders placed in March 2018.

## Limitations
This is observational data, so it does not prove cause. Product category and item damage were not controlled for. Route rankings cover single-seller orders and routes with at least 100 orders.

## Tools
Python, SQL (SQLite), pandas, statsmodels, Power BI

## How to run
1. Download the Olist Brazilian E-Commerce dataset from Kaggle into `data/`.
2. `pip install pandas scipy statsmodels`
3. Run `load.py`, `build.py`, `model.py`, `routes.py`, `priority.py`, `export.py`.