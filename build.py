import pandas as pd
import sqlite3

con = sqlite3.connect("olist.db")

con.executescript("""
DROP TABLE IF EXISTS analysis;

CREATE TABLE analysis AS
WITH items AS (
    SELECT order_id,
           COUNT(*) AS item_count,
           COUNT(DISTINCT seller_id) AS seller_count,
           SUM(price) AS total_price,
           SUM(freight_value) AS total_freight
    FROM order_items
    GROUP BY order_id
),
reviews AS (
    SELECT order_id, review_score,
           ROW_NUMBER() OVER (
               PARTITION BY order_id
               ORDER BY review_answer_timestamp DESC
           ) AS rn
    FROM order_reviews
)
SELECT o.order_id, c.customer_state,
       i.item_count, i.seller_count, i.total_price, i.total_freight,
       r.review_score,
       date(o.order_delivered_customer_date) >
       date(o.order_estimated_delivery_date) AS is_late
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN items i ON o.order_id = i.order_id
LEFT JOIN reviews r ON o.order_id = r.order_id AND r.rn = 1
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL;
""")

print(pd.read_sql("""
SELECT is_late,
       COUNT(*) AS orders,
       COUNT(review_score) AS reviewed,
       ROUND(AVG(review_score), 2) AS avg_score
FROM analysis
GROUP BY is_late
""", con).to_string(index=False))

con.close()