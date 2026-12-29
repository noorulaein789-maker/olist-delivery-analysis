import pandas as pd
import sqlite3

con = sqlite3.connect("olist.db")

df = pd.read_sql("""
WITH one_seller AS (
    SELECT DISTINCT order_id, seller_id FROM order_items
)
SELECT a.*,
       date(o.order_purchase_timestamp) AS purchase_date,
       CASE WHEN a.seller_count = 1
            THEN s.seller_state || ' to ' || a.customer_state
       END AS route
FROM analysis a
JOIN orders o ON a.order_id = o.order_id
LEFT JOIN one_seller x
       ON a.order_id = x.order_id AND a.seller_count = 1
LEFT JOIN sellers s ON x.seller_id = s.seller_id
""", con)

df.to_csv("dashboard.csv", index=False)
print(df.shape)
con.close()