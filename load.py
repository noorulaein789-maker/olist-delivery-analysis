import pandas as pd
import sqlite3
from pathlib import Path

con = sqlite3.connect("olist.db")

for file in Path("data").glob("*.csv"):
    name = file.stem.replace("olist_", "").replace("_dataset", "")
    df = pd.read_csv(file)
    df.to_sql(name, con, if_exists="replace", index=False)
    print(name, df.shape)

query = """
SELECT order_status, COUNT(*) AS orders,
       SUM(order_delivered_customer_date IS NULL) AS missing_delivery_date
FROM orders
GROUP BY order_status
ORDER BY orders DESC
"""
print(pd.read_sql(query, con))
con.close()