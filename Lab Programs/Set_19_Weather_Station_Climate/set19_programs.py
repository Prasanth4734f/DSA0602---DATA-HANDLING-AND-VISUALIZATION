import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Weather_Station_Monthly.csv"))

# ---------------------------------------------------------
# Question 1: Temperature Range (fill_between) + Avg_Temp_C
# ---------------------------------------------------------
plt.figure(figsize=(9, 4.5))
plt.fill_between(df["Month"], df["Min_Temp_C"], df["Max_Temp_C"], color="orange", alpha=0.25, label="Min-Max Range")
plt.plot(df["Month"], df["Avg_Temp_C"], marker="o", color="crimson", linewidth=2, label="Avg Temp (C)")
plt.title("Q1: Monthly Temperature Range and Average")
plt.xlabel("Month")
plt.ylabel("Temperature (C)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_temp_range_band.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Polar Bar Chart (Rainfall Rose) vs Cartesian Bar
# ---------------------------------------------------------
fig = plt.figure(figsize=(12, 5))
ax1 = fig.add_subplot(1, 2, 1, projection="polar")
theta = np.linspace(0, 2 * np.pi, len(df), endpoint=False)
width = (2 * np.pi) / len(df) * 0.85
ax1.bar(theta, df["Rainfall_mm"], width=width, color="steelblue", edgecolor="black", alpha=0.8)
ax1.set_theta_zero_location("N")
ax1.set_theta_direction(-1)
ax1.set_xticks(theta)
ax1.set_xticklabels(df["Month"])
ax1.set_title("Q2a: Rainfall Rose (Polar)", pad=18)

ax2 = fig.add_subplot(1, 2, 2)
ax2.bar(df["Month"], df["Rainfall_mm"], color="steelblue", edgecolor="black")
ax2.set_title("Q2b: Monthly Rainfall (Cartesian)")
ax2.set_ylabel("Rainfall (mm)")
ax2.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_rainfall_polar_vs_bar.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Climograph (Dual Axis with twinx)
# ---------------------------------------------------------
fig, ax1 = plt.subplots(figsize=(9, 5))
ax1.bar(df["Month"], df["Rainfall_mm"], color="skyblue", edgecolor="black", label="Rainfall (mm)")
ax1.set_ylabel("Rainfall (mm)", color="steelblue")
ax1.tick_params(axis="y", labelcolor="steelblue")

ax2 = ax1.twinx()
ax2.plot(df["Month"], df["Avg_Temp_C"], color="crimson", marker="o", linewidth=2, label="Avg Temp (C)")
ax2.set_ylabel("Avg Temp (C)", color="crimson")
ax2.tick_params(axis="y", labelcolor="crimson")

plt.title("Q3: Climograph (Rainfall Bars + Avg Temperature Line)")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_climograph_twinx.png"), dpi=150)
plt.close()

print("=== Q2: Wettest Months ===")
print(df.sort_values("Rainfall_mm", ascending=False).head(3)[["Month", "Rainfall_mm"]].to_string(index=False))
