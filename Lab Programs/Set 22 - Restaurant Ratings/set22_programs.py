import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import skew

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Restaurant_Ratings.csv"))

# ---------------------------------------------------------
# Question 1: Histograms of Votes Before & After np.log() + Skewness
# ---------------------------------------------------------
log_votes = np.log(df["Votes"])
print(f"=== Q1: Skewness ===\nRaw Votes Skewness: {skew(df['Votes']):.4f}\nLog Votes Skewness: {skew(log_votes):.4f}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
ax1.hist(df["Votes"], bins=5, color="steelblue", edgecolor="black")
ax1.set_title(f"Raw Votes (Skew = {skew(df['Votes']):.2f})")
ax1.set_xlabel("Votes")
ax1.set_ylabel("Frequency")

ax2.hist(log_votes, bins=5, color="darkorange", edgecolor="black")
ax2.set_title(f"Log(Votes) (Skew = {skew(log_votes):.2f})")
ax2.set_xlabel("log(Votes)")

plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_votes_log_hist.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Bean-plot Style (Violin inner='stick')
# ---------------------------------------------------------
plt.figure(figsize=(7, 5))
sns.violinplot(data=df, x="Online_Order", y="Rating", inner="stick", hue="Online_Order", palette="Pastel1", legend=False)
plt.title("Q2: Rating by Online Order (Bean-Plot Style)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_rating_beanplot.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Cost vs Rating Faceted by Table_Booking
# ---------------------------------------------------------
g = sns.relplot(
    data=df, x="Avg_Cost_for_Two", y="Rating", col="Table_Booking",
    kind="scatter", s=110, alpha=0.8, height=4.5, aspect=1.05
)
g.fig.suptitle("Q3: Cost for Two vs Rating by Table Booking", y=1.04)
g.savefig(os.path.join(BASE_DIR, "q3_cost_rating_facet.png"), dpi=150, bbox_inches="tight")
plt.close("all")
