import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Smart_Home_Sensors.csv"))
df["Timestamp"] = pd.to_datetime(df["Timestamp"])
df = df.sort_values("Timestamp")

# ---------------------------------------------------------
# Question 1: CO2_ppm Over Time + 3-Point Moving Average
# ---------------------------------------------------------
df["CO2_MA3"] = df["CO2_ppm"].rolling(window=3).mean()

plt.figure(figsize=(9, 4.5))
plt.plot(df["Timestamp"], df["CO2_ppm"], marker="o", label="Raw CO2 (ppm)", color="steelblue")
plt.plot(df["Timestamp"], df["CO2_MA3"], marker="s", linestyle="--", linewidth=2, label="3-Point Moving Avg", color="darkorange")
plt.title("Q1: CO2 Levels Over Time with 3-Point Moving Average")
plt.xlabel("Timestamp")
plt.ylabel("CO2 (ppm)")
plt.xticks(rotation=25)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_co2_moving_avg.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Mean Temperature_C by Occupancy (+/- 1 SD)
# ---------------------------------------------------------
occ_stats = df.groupby("Occupancy")["Temperature_C"].agg(["mean", "std"])
print("=== Q2: Temperature by Occupancy ===")
print(occ_stats)

labels = ["Unoccupied (0)", "Occupied (1)"]
plt.figure(figsize=(6, 4.5))
plt.bar(labels, occ_stats["mean"], yerr=occ_stats["std"], capsize=8, color=["#7f7f7f", "#2ca02c"], edgecolor="black", alpha=0.85)
plt.title("Q2: Mean Temperature by Occupancy (+/- 1 SD)")
plt.ylabel("Temperature (C)")
plt.ylim(0, 35)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_temp_occupancy_bar.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Light_Lux vs CO2_ppm (colorblind palette)
# ---------------------------------------------------------
plt.figure(figsize=(7.5, 5))
sns.scatterplot(data=df, x="Light_Lux", y="CO2_ppm", hue="Occupancy", palette="colorblind", s=120, style="Occupancy")
plt.title("Q3: Light (Lux) vs CO2 (ppm) by Occupancy")
plt.xlabel("Light (Lux)")
plt.ylabel("CO2 (ppm)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_light_co2_colorblind.png"), dpi=150)
plt.close()
