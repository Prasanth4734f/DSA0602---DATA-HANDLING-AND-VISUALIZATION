import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "EV_Charging_Sessions.csv"))

# ---------------------------------------------------------
# Question 1: Radial Bar Chart (Polar) vs Cartesian Bar Chart
# ---------------------------------------------------------
fig = plt.figure(figsize=(13, 5))

# Polar subplot
ax1 = fig.add_subplot(1, 2, 1, projection="polar")
theta = (df["Start_Hour"] / 24.0) * 2 * np.pi
width = (2 * np.pi) / 24.0 * 0.85
bars = ax1.bar(theta, df["Energy_kWh"], width=width, alpha=0.8, edgecolor="black")
ax1.set_theta_zero_location("N")
ax1.set_theta_direction(-1)
ax1.set_xticks(np.linspace(0, 2 * np.pi, 8, endpoint=False))
ax1.set_xticklabels([f"{h:02d}:00" for h in range(0, 24, 3)])
ax1.set_title("Q1a: Energy (kWh) by Start Hour (Polar)", pad=18)

# Cartesian subplot
ax2 = fig.add_subplot(1, 2, 2)
ax2.bar(df["Start_Hour"], df["Energy_kWh"], width=0.8, color="steelblue", edgecolor="black")
ax2.set_xticks(range(0, 24, 2))
ax2.set_xlabel("Start Hour (24h)")
ax2.set_ylabel("Energy (kWh)")
ax2.set_title("Q1b: Energy (kWh) by Start Hour (Cartesian)")
ax2.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_polar_vs_cartesian.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Violin Plot + Stripplot of Duration_min by Charger_Type
# ---------------------------------------------------------
plt.figure(figsize=(7, 5))
sns.violinplot(data=df, x="Charger_Type", y="Duration_min", inner="quartile", palette="Pastel1", hue="Charger_Type", legend=False)
sns.stripplot(data=df, x="Charger_Type", y="Duration_min", jitter=True, color="black", size=7)
plt.title("Q2: Charging Duration by Charger Type")
plt.xlabel("Charger Type")
plt.ylabel("Duration (min)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_duration_violin.png"), dpi=150)
plt.close()

print("=== Q2: Duration Summary by Charger_Type ===")
print(df.groupby("Charger_Type")["Duration_min"].agg(["count", "median", "mean", "min", "max", "std"]))

# ---------------------------------------------------------
# Question 3: Cost per kWh & Cleveland Dot Plot by Station_City
# ---------------------------------------------------------
df["Cost_per_kWh"] = df["Cost_Rs"] / df["Energy_kWh"]
city_avg = df.groupby("Station_City")["Cost_per_kWh"].mean().sort_values(ascending=True)

plt.figure(figsize=(8, 4.5))
plt.hlines(y=city_avg.index, xmin=0, xmax=city_avg.values, color="grey", linestyles="--", alpha=0.6)
plt.plot(city_avg.values, city_avg.index, "o", markersize=10, color="darkorange")
for city, val in city_avg.items():
    plt.text(val + 0.15, city, f"Rs {val:.2f}", va="center", fontsize=10)
plt.xlim(0, city_avg.max() + 2.5)
plt.xlabel("Average Cost per kWh (Rs)")
plt.ylabel("Station City")
plt.title("Q3: Average Cost per kWh by Station City (Cleveland Dot Plot)")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_cleveland_dot_plot.png"), dpi=150)
plt.close()

print("\n=== Q3: Cost per kWh per Session ===")
print(df[["Session_ID", "Station_City", "Charger_Type", "Energy_kWh", "Cost_Rs", "Cost_per_kWh"]])
print("\n=== Q3: Average Cost per kWh by City (High to Low) ===")
print(city_avg.sort_values(ascending=False))
