import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Hotel_Bookings.csv"))

# ---------------------------------------------------------
# Question 1: Histogram + KDE + Rugplot of Lead_Time_days
# ---------------------------------------------------------
plt.figure(figsize=(8, 4.5))
sns.histplot(data=df, x="Lead_Time_days", kde=True, bins=6, color="steelblue")
sns.rugplot(data=df, x="Lead_Time_days", color="crimson", height=0.08)
plt.title("Q1: Lead Time Distribution (Histogram + KDE + Rug)")
plt.xlabel("Lead Time (days)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_lead_time_kde_rug.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Countplot of Booking_Channel by Cancelled + Rate Labels
# ---------------------------------------------------------
plt.figure(figsize=(7.5, 5))
ax = sns.countplot(data=df, x="Booking_Channel", hue="Cancelled", palette="Set2")
rates = df.groupby("Booking_Channel")["Cancelled"].apply(lambda s: (s == "Yes").mean() * 100)
print("=== Q2: Cancellation Rate by Channel (%) ===")
print(rates)

for i, ch in enumerate(df["Booking_Channel"].unique()):
    pass
for i, tick in enumerate(ax.get_xticklabels()):
    ch = tick.get_text()
    ax.text(i, ax.get_ylim()[1] * 0.9, f"Cancel: {rates[ch]:.1f}%", ha="center", fontweight="bold", fontsize=9)

plt.title("Q2: Bookings by Channel & Cancellation Status")
plt.ylabel("Count")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_channel_cancellation.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Notched Boxplot vs Violin Plot of ADR_Rs by Hotel_Type
# ---------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
sns.boxplot(data=df, x="Hotel_Type", y="ADR_Rs", notch=True, ax=ax1, hue="Hotel_Type", palette="Pastel1", legend=False)
ax1.set_title("Notched Boxplot (ADR by Hotel Type)")
ax1.grid(axis="y", linestyle="--", alpha=0.4)

sns.violinplot(data=df, x="Hotel_Type", y="ADR_Rs", ax=ax2, hue="Hotel_Type", palette="Pastel2", legend=False)
ax2.set_title("Violin Plot (ADR by Hotel Type)")
ax2.grid(axis="y", linestyle="--", alpha=0.4)

fig.suptitle("Q3: ADR Comparison — Notched Boxplot vs Violin Plot", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_adr_box_vs_violin.png"), dpi=150, bbox_inches="tight")
plt.close()
