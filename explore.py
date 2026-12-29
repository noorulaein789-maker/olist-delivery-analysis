import pandas as pd
import sqlite3

con = sqlite3.connect("olist.db")

for table in ["orders", "order_items", "order_reviews"]:
    query = f"""
    SELECT COUNT(*) AS total_rows,
           COUNT(DISTINCT order_id) AS unique_orders
    FROM {table}
    """
    print(f"\n{table}")
    print(pd.read_sql(query, con).to_string(index=False))

con.close()