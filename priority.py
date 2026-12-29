import pandas as pd
import sqlite3

con = sqlite3.connect("olist.db")

result = pd.read_sql("""
WITH one_seller AS (
    SELECT DISTINCT order_id, seller_id FROM order_items
)
SELECT s.seller_state, a.customer_state,
       COUNT(*) AS orders,
       SUM(a.is_late) AS late_orders,
       ROUND(100.0 * AVG(a.is_late), 1) AS late_pct,
       ROUND(SUM(a.is_late) - COUNT(*) *
             (SELECT AVG(is_late) FROM analysis)) AS excess_late
FROM analysis a
JOIN one_seller x ON a.order_id = x.order_id
JOIN sellers s ON x.seller_id = s.seller_id
WHERE a.seller_count = 1
GROUP BY s.seller_state, a.customer_state
HAVING COUNT(*) >= 100
ORDER BY excess_late DESC
LIMIT 10
""", con)

print(result.to_string(index=False))
result.to_csv("priority_routes.csv", index=False)
con.close()