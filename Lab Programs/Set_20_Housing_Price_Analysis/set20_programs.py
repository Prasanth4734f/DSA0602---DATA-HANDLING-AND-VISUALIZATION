import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Housing_Prices.csv"))
df["Price_per_sqft_Rs"] = (df["Price_Lakh"] * 100000) / df["Area_sqft"]

# ---------------------------------------------------------
# Question 1: Raincloud-style Plot (Violin + Boxplot + Stripplot)
# ---------------------------------------------------------
plt.figure(figsize=(7.5, 5))
sns.violinplot(data=df, x="Locality_Type", y="Price_per_sqft_Rs", inner=None, color="lightblue", cut=0)
sns.boxplot(data=df, x="Locality_Type", y="Price_per_sqft_Rs", width=0.2, boxprops={"zorder": 2}, color="white")
sns.stripplot(data=df, x="Locality_Type", y="Price_per_sqft_Rs", color="black", size=7, jitter=True, zorder=3)
plt.title("Q1: Price per sq.ft by Locality Type (Raincloud Style)")
plt.ylabel("Price per sq.ft (Rs)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_raincloud_locality.png"), dpi=150)
plt.close()

print("=== Q1: Mean Price per sq.ft (Rs) ===")
print(df.groupby("Locality_Type")["Price_per_sqft_Rs"].mean())

# ---------------------------------------------------------
# Question 2: lmplot(col='Locality_Type') Area vs Price
# ---------------------------------------------------------
g = sns.lmplot(data=df, x="Area_sqft", y="Price_Lakh", col="Locality_Type", height=4.5, aspect=1.05)
g.fig.suptitle("Q2: Area vs Price by Locality Type", y=1.04)
g.savefig(os.path.join(BASE_DIR, "q2_area_price_lmplot.png"), dpi=150, bbox_inches="tight")
plt.close("all")

# ---------------------------------------------------------
# Question 3: Distance_Metro_km vs Price_per_sqft (LOWESS + <= 1.5 km highlight)
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x="Distance_Metro_km", y="Price_per_sqft_Rs", lowess=True, scatter=False, color="navy", line_kws={"linewidth": 2})
near = df[df["Distance_Metro_km"] <= 1.5]
far = df[df["Distance_Metro_km"] > 1.5]
plt.scatter(far["Distance_Metro_km"], far["Price_per_sqft_Rs"], color="grey", s=90, label="> 1.5 km from Metro")
plt.scatter(near["Distance_Metro_km"], near["Price_per_sqft_Rs"], color="crimson", s=110, label="<= 1.5 km from Metro")
plt.title("Q3: Metro Distance vs Price per sq.ft (LOWESS)")
plt.xlabel("Distance to Metro (km)")
plt.ylabel("Price per sq.ft (Rs)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_metro_lowess.png"), dpi=150)
plt.close()
