import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import zscore

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Fitness_Tracker_Data.csv"))
num_cols = ["Age", "Daily_Steps", "Active_Minutes", "Calories_Burned", "Sleep_Hours", "Resting_HR"]

# ---------------------------------------------------------
# Question 1: Clustered Correlogram (coolwarm)
# ---------------------------------------------------------
corr = df[num_cols].corr()
print("=== Q1: Correlation Matrix ===")
print(corr.round(2))

g = sns.clustermap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, figsize=(7, 6))
g.fig.suptitle("Q1: Clustered Correlogram of Fitness Metrics", y=1.02)
g.savefig(os.path.join(BASE_DIR, "q1_clustered_correlogram.png"), dpi=150, bbox_inches="tight")
plt.close("all")

# ---------------------------------------------------------
# Question 2: Scatter + KDE Contours (Daily_Steps vs Sleep_Hours)
# ---------------------------------------------------------
plt.figure(figsize=(7.5, 5))
sns.scatterplot(data=df, x="Daily_Steps", y="Sleep_Hours", alpha=0.6, s=110, color="navy")
sns.kdeplot(data=df, x="Daily_Steps", y="Sleep_Hours", levels=4, color="teal", linewidths=1.2)
plt.title("Q2: Daily Steps vs Sleep Hours with Density Contours")
plt.xlabel("Daily Steps")
plt.ylabel("Sleep Hours")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_steps_sleep_kde.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Z-score Standardised Heatmap (RdBu_r, center=0)
# ---------------------------------------------------------
z_df = df.set_index("User_ID")[num_cols].apply(zscore)
plt.figure(figsize=(8.5, 5))
sns.heatmap(z_df, annot=True, fmt=".2f", cmap="RdBu_r", center=0, linewidths=0.5)
plt.title("Q3: Standardised User Profiles (Z-Scores)")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_zscore_heatmap.png"), dpi=150)
plt.close()
