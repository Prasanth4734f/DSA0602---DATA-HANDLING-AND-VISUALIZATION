import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Flight_Delay_Records.csv"))

# ---------------------------------------------------------
# Question 1: Dep_Delay vs Arr_Delay with y = x Reference Line
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(7, 5))
ax.scatter(df["Dep_Delay_min"], df["Arr_Delay_min"], s=100, color="steelblue", edgecolors="black")
for _, r in df.iterrows():
    ax.annotate(r["Flight_ID"], (r["Dep_Delay_min"], r["Arr_Delay_min"]), textcoords="offset points", xytext=(6, 4))
ax.axline((0, 0), slope=1, color="red", linestyle="--", linewidth=1.5, label="y = x (No change in delay)")
ax.set_title("Q1: Departure Delay vs Arrival Delay")
ax.set_xlabel("Departure Delay (min)")
ax.set_ylabel("Arrival Delay (min)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_dep_vs_arr_delay.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: ECDF of Arr_Delay_min with 15-min Vertical Line
# ---------------------------------------------------------
plt.figure(figsize=(7.5, 5))
sns.ecdfplot(data=df, x="Arr_Delay_min", linewidth=2, color="navy")
plt.axvline(15, color="crimson", linestyle="--", linewidth=1.5, label="15 min On-Time Threshold")
on_time_pct = (df["Arr_Delay_min"] <= 15).mean() * 100
plt.title(f"Q2: ECDF of Arrival Delay ({on_time_pct:.1f}% <= 15 min)")
plt.xlabel("Arrival Delay (min)")
plt.ylabel("Proportion")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_arr_delay_ecdf.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Mean & SE of Arr_Delay_min by Airline
# ---------------------------------------------------------
stats = df.groupby("Airline")["Arr_Delay_min"].agg(["mean", "sem"])
print("=== Q3: Arrival Delay by Airline (Mean & SE) ===")
print(stats)

plt.figure(figsize=(7, 4.5))
plt.errorbar(stats.index, stats["mean"], yerr=stats["sem"], fmt="o", markersize=9, capsize=6, color="darkorange", ecolor="black")
plt.title("Q3: Mean Arrival Delay by Airline (+/- 1 SE)")
plt.xlabel("Airline")
plt.ylabel("Arrival Delay (min)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_airline_errorbar.png"), dpi=150)
plt.close()
