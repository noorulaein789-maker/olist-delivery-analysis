import pandas as pd
import sqlite3
from scipy.stats import mannwhitneyu
import statsmodels.formula.api as smf

con = sqlite3.connect("olist.db")
df = pd.read_sql("SELECT * FROM analysis", con)
con.close()

df = df.dropna(subset=["review_score"])

late = df[df.is_late == 1].review_score
on_time = df[df.is_late == 0].review_score
print("p-value:", mannwhitneyu(late, on_time).pvalue)

model = smf.ols(
    "review_score ~ is_late + item_count + seller_count"
    " + total_price + total_freight + C(customer_state)",
    data=df,
).fit(cov_type="HC3")

print("Effect of being late:", round(model.params["is_late"], 2))
print("95% interval:", model.conf_int().loc["is_late"].round(2).tolist())