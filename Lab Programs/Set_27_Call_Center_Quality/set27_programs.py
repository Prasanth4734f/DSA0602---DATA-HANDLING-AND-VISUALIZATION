import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import spearmanr

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Call_Center_Log.csv"))

# ---------------------------------------------------------
# Question 1: Overlapping KDE Plots of Handle_Time_min by Channel
# ---------------------------------------------------------
plt.figure(figsize=(8, 4.5))
sns.kdeplot(data=df, x="Handle_Time_min", hue="Channel", fill=True, alpha=0.4, warn_singular=False)
plt.title("Q1: Handle Time Distribution by Channel")
plt.xlabel("Handle Time (min)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_handle_time_kde.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Diverging Stacked Bar Chart of CSAT (Likert 1-5) by Agent
# ---------------------------------------------------------
ct = pd.crosstab(df["Agent"], df["CSAT"]).reindex(columns=[1, 2, 3, 4, 5], fill_value=0)
ct_pct = ct.div(ct.sum(axis=1), axis=0) * 100
left_neg = -(ct_pct[1] + ct_pct[2] + ct_pct[3] / 2)

plt.figure(figsize=(8, 4.5))
colors = ["#d7191c", "#fdae61", "#ffffbf", "#a6d96a", "#1a9641"]
curr_left = left_neg.copy()
for col, c in zip([1, 2, 3, 4, 5], colors):
    plt.barh(ct_pct.index, ct_pct[col], left=curr_left, color=c, edgecolor="black", label=f"CSAT {col}")
    curr_left += ct_pct[col]
plt.axvline(0, color="black", linewidth=1.2)
plt.title("Q2: CSAT Likert Scale by Agent (Centred at 3)")
plt.xlabel("Percentage (%)")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_csat_likert.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Wait_Time_sec vs CSAT + Spearman Correlation
# ---------------------------------------------------------
rho, pval = spearmanr(df["Wait_Time_sec"], df["CSAT"])
print(f"=== Q3: Spearman Correlation ===\nrho = {rho:.4f}, p-value = {pval:.4f}")

plt.figure(figsize=(7.5, 4.5))
jitter_y = df["CSAT"] + np.random.uniform(-0.1, 0.1, size=len(df))
plt.scatter(df["Wait_Time_sec"], jitter_y, s=110, color="crimson", edgecolors="black")
plt.title(f"Q3: Wait Time vs CSAT (Spearman rho = {rho:.2f})")
plt.xlabel("Wait Time (sec)")
plt.ylabel("CSAT (1-5)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_wait_vs_csat.png"), dpi=150)
plt.close()
