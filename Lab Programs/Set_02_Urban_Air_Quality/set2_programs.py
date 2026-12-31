import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Air_Quality_Index.csv"))

# ---------------------------------------------------------
# Question 1: Melt & Grouped Bar Chart with 60 ug/m3 Reference Line
# ---------------------------------------------------------
df_long = df.melt(
    id_vars=["City", "Station", "Month", "AQI_Category"],
    value_vars=["PM2_5", "PM10", "NO2"],
    var_name="Pollutant",
    value_name="Concentration",
)

plt.figure(figsize=(10, 5))
sns.barplot(data=df_long, x="Station", y="Concentration", hue="Pollutant", palette="Set2")
plt.axhline(60, color="red", linestyle="--", linewidth=1.5, label="60 ug/m3 Threshold")
plt.title("Q1: Pollutant Concentrations by Station")
plt.xlabel("Station")
plt.ylabel("Concentration (ug/m3)")
plt.xticks(rotation=15)
plt.legend(title="Pollutant / Limit")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_grouped_pollutants.png"), dpi=150)
plt.close()

print("=== Q1: Stations exceeding 60 ug/m3 (PM2_5) ===")
print(df[df["PM2_5"] > 60][["City", "Station", "PM2_5", "PM10", "NO2"]])

# ---------------------------------------------------------
# Question 2: Heatmap (Station x Pollutant) with 'viridis'
# ---------------------------------------------------------
heat_df = df.set_index("Station")[["PM2_5", "PM10", "NO2"]]
plt.figure(figsize=(7, 5))
sns.heatmap(heat_df, annot=True, fmt="d", cmap="viridis", linewidths=0.5)
plt.title("Q2: Pollutant Levels Heatmap (Viridis)")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_pollutant_heatmap.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Ordered Categorical Bar Chart with 'Reds' Palette
# ---------------------------------------------------------
order = ["Good", "Satisfactory", "Poor", "Very Poor", "Severe"]
df["AQI_Category"] = pd.Categorical(df["AQI_Category"], categories=order, ordered=True)
counts = df["AQI_Category"].value_counts().reindex(order, fill_value=0)

plt.figure(figsize=(8, 4.5))
sns.barplot(x=counts.index, y=counts.values, hue=counts.index, palette="Reds", legend=False)
plt.title("Q3: Number of Readings by AQI Category")
plt.xlabel("AQI Category")
plt.ylabel("Number of Readings")
plt.yticks(range(0, counts.max() + 2))
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_aqi_severity_bar.png"), dpi=150)
plt.close()

print("\n=== Q3: AQI Category vs Month ===")
print(df[["Station", "Month", "AQI_Category"]].sort_values("AQI_Category"))
