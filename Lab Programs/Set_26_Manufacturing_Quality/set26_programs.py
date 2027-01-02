import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Production_Quality.csv"))
df["Defect_Rate_pct"] = (df["Defects"] / df["Units_Produced"]) * 100

# ---------------------------------------------------------
# Question 1: Control Chart of Defect Rate (%) with +/- 3 SD
# ---------------------------------------------------------
mean_dr = df["Defect_Rate_pct"].mean()
sd_dr = df["Defect_Rate_pct"].std()
ucl, lcl = mean_dr + 3 * sd_dr, max(0, mean_dr - 3 * sd_dr)

fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(df["Batch_ID"], df["Defect_Rate_pct"], marker="o", color="navy", linewidth=2)
ax.axhline(mean_dr, color="green", linestyle="-", label=f"Mean ({mean_dr:.2f}%)")
ax.axhline(ucl, color="red", linestyle="--", label=f"+3 SD ({ucl:.2f}%)")
ax.axhline(lcl, color="red", linestyle="--", label=f"-3 SD ({lcl:.2f}%)")
ax.set_title("Q1: Defect Rate Control Chart")
ax.set_ylabel("Defect Rate (%)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_control_chart.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Pareto Chart of Defects by Machine
# ---------------------------------------------------------
pareto = df.groupby("Machine")["Defects"].sum().sort_values(ascending=False)
cum_pct = pareto.cumsum() / pareto.sum() * 100

fig, ax1 = plt.subplots(figsize=(7.5, 4.5))
ax1.bar(pareto.index, pareto.values, color="steelblue", edgecolor="black")
ax1.set_ylabel("Total Defects", color="steelblue")
ax2 = ax1.twinx()
ax2.plot(pareto.index, cum_pct.values, color="crimson", marker="o", linewidth=2)
ax2.set_ylabel("Cumulative %", color="crimson")
ax2.set_ylim(0, 110)
plt.title("Q2: Pareto Chart of Defects by Machine")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_pareto_defects.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Vibration vs Defect Rate (regplot + Shift)
# ---------------------------------------------------------
plt.figure(figsize=(7.5, 5))
sns.regplot(data=df, x="Vibration_mm_s", y="Defect_Rate_pct", scatter=False, color="black")
sns.scatterplot(data=df, x="Vibration_mm_s", y="Defect_Rate_pct", hue="Shift", s=120, zorder=3)
plt.title("Q3: Vibration vs Defect Rate by Shift")
plt.xlabel("Vibration (mm/s)")
plt.ylabel("Defect Rate (%)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_vibration_defect_reg.png"), dpi=150)
plt.close()

print("=== Q2: Total Defects by Machine ===")
print(pareto)
