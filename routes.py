import pandas as pd
import sqlite3

con = sqlite3.connect("olist.db")

print(pd.read_sql("""
SELECT a.is_late,
       ROUND(AVG(julianday(o.order_approved_at)
           - julianday(o.order_purchase_timestamp)), 1) AS approval_days,
       ROUND(AVG(julianday(o.order_delivered_carrier_date)
           - julianday(o.order_approved_at)), 1) AS dispatch_days,
       ROUND(AVG(julianday(o.order_delivered_customer_date)
           - julianday(o.order_delivered_carrier_date)), 1) AS transit_days
FROM analysis a
JOIN orders o ON a.order_id = o.order_id
GROUP BY a.is_late
""", con).to_string(index=False))

print(pd.read_sql("""
WITH one_seller AS (
    SELECT DISTINCT order_id, seller_id
    FROM order_items
)
SELECT s.seller_state, a.customer_state,
       COUNT(*) AS orders,
       SUM(a.is_late) AS late_orders,
       ROUND(100.0 * AVG(a.is_late), 1) AS late_pct
FROM analysis a
JOIN one_seller x ON a.order_id = x.order_id
JOIN sellers s ON x.seller_id = s.seller_id
WHERE a.seller_count = 1
GROUP BY s.seller_state, a.customer_state
HAVING COUNT(*) >= 100
ORDER BY late_orders DESC
LIMIT 10
""", con).to_string(index=False))

con.close()