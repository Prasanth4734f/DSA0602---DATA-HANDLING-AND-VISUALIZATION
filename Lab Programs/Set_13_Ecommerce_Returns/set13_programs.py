import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.graphics.mosaicplot import mosaic
import plotly.express as px

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Ecommerce_Returns.csv"))

# ---------------------------------------------------------
# Question 1: Mosaic Plot of Category vs Returned
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
mosaic(df, ["Category", "Returned"], title="Q1: Mosaic Plot of Category vs Returned")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_mosaic_plot.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Boxplot + Stripplot of Discount_pct by Returned
# ---------------------------------------------------------
plt.figure(figsize=(6.5, 5))
sns.boxplot(data=df, x="Returned", y="Discount_pct", hue="Returned", palette="Set2", legend=False)
sns.stripplot(data=df, x="Returned", y="Discount_pct", color="black", size=7, jitter=True)
plt.title("Q2: Discount (%) by Return Status")
plt.ylabel("Discount (%)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_discount_boxplot.png"), dpi=150)
plt.close()

print("=== Q2: Discount Summary by Returned ===")
print(df.groupby("Returned")["Discount_pct"].agg(["count", "mean", "median", "min", "max"]))

# ---------------------------------------------------------
# Question 3: Parallel Categories (Category -> Returned -> Return_Reason)
# ---------------------------------------------------------
fig = px.parallel_categories(
    df, dimensions=["Category", "Returned", "Return_Reason"],
    title="Q3: E-commerce Return Pathways"
)
fig.write_html(os.path.join(BASE_DIR, "q3_parallel_categories.html"))
