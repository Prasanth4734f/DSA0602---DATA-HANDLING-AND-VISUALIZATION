import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Solar_Plant_Generation.csv"))

# ---------------------------------------------------------
# Question 1: Inverter Efficiency Grouped Bar Chart
# ---------------------------------------------------------
df["Efficiency_pct"] = (df["AC_Power_kW"] / df["DC_Power_kW"]) * 100
print("=== Q1: Inverter Efficiency (%) ===")
print(df[["Date", "Plant", "Efficiency_pct"]].to_string(index=False))

plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Date", y="Efficiency_pct", hue="Plant", palette="Set2")
plt.ylim(90, 98)
plt.title("Q1: Inverter Efficiency (%) by Date and Plant")
plt.ylabel("Inverter Efficiency (%)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_inverter_efficiency.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: OLS + 95% Confidence Band vs 95% Prediction Band
# ---------------------------------------------------------
df_sorted = df.sort_values("Irradiance_W_m2")
X = sm.add_constant(df_sorted["Irradiance_W_m2"])
model = sm.OLS(df_sorted["AC_Power_kW"], X).fit()
pred = model.get_prediction(X).summary_frame(alpha=0.05)

plt.figure(figsize=(8, 5))
plt.scatter(df_sorted["Irradiance_W_m2"], df_sorted["AC_Power_kW"], color="black", zorder=4, label="Observed")
plt.plot(df_sorted["Irradiance_W_m2"], pred["mean"], color="red", linewidth=2, label="OLS Fit")
plt.fill_between(df_sorted["Irradiance_W_m2"], pred["mean_ci_lower"], pred["mean_ci_upper"], color="red", alpha=0.25, label="95% Confidence Band")
plt.fill_between(df_sorted["Irradiance_W_m2"], pred["obs_ci_lower"], pred["obs_ci_upper"], color="blue", alpha=0.12, label="95% Prediction Band")
plt.title("Q2: AC Power vs Irradiance (Confidence vs Prediction Bands)")
plt.xlabel("Irradiance (W/m2)")
plt.ylabel("AC Power (kW)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_confidence_vs_prediction.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Module_Temp_C & Ambient_Temp_C with Direct Labels
# ---------------------------------------------------------
plt.figure(figsize=(9, 5))
colors = {"Plant_A": "#1f77b4", "Plant_B": "#ff7f0e"}
for plant, grp in df.groupby("Plant"):
    grp = grp.sort_values("Date")
    plt.plot(grp["Date"], grp["Module_Temp_C"], marker="o", color=colors[plant], linestyle="-", linewidth=2)
    plt.text(grp["Date"].iloc[-1], grp["Module_Temp_C"].iloc[-1], f" {plant} Module", va="center", color=colors[plant], fontsize=9, fontweight="bold")
    plt.plot(grp["Date"], grp["Ambient_Temp_C"], marker="s", color=colors[plant], linestyle="--", linewidth=2)
    plt.text(grp["Date"].iloc[-1], grp["Ambient_Temp_C"].iloc[-1], f" {plant} Ambient", va="center", color=colors[plant], fontsize=9)

plt.title("Q3: Module vs Ambient Temperature (Direct Line Labels)")
plt.xlabel("Date")
plt.ylabel("Temperature (C)")
plt.xlim(-0.2, 2.65)
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_temp_direct_labels.png"), dpi=150)
plt.close()
