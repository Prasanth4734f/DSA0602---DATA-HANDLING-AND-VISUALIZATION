import os
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Earthquake_Events.csv"))

# ---------------------------------------------------------
# Question 1: World Map (Robinson-style Natural Earth)
# ---------------------------------------------------------
fig = px.scatter_geo(
    df, lat="Latitude", lon="Longitude", size="Magnitude", color="Depth_km",
    hover_name="Region", projection="natural earth",
    title="Q1: Global Earthquake Events (Size = Magnitude, Color = Depth km)"
)
fig.write_html(os.path.join(BASE_DIR, "q1_earthquake_map.html"))

# ---------------------------------------------------------
# Question 2: Magnitude vs Depth_km (Inverted Y-Axis)
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.5, 5))
ax.scatter(df["Magnitude"], df["Depth_km"], s=110, color="crimson", edgecolors="black")
for _, r in df.iterrows():
    ax.annotate(r["Region"], (r["Magnitude"], r["Depth_km"]), textcoords="offset points", xytext=(6, 4), fontsize=9)
ax.invert_yaxis()
ax.set_title("Q2: Magnitude vs Depth (Inverted Depth Axis)")
ax.set_xlabel("Magnitude")
ax.set_ylabel("Depth (km) [deeper = lower]")
ax.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_magnitude_depth.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Energy Released (10^(1.5*M + 4.8) J) on Log Scale
# ---------------------------------------------------------
df["Energy_Joules"] = 10 ** (1.5 * df["Magnitude"] + 4.8)
df_s = df.sort_values("Energy_Joules")

plt.figure(figsize=(8, 4.5))
plt.bar(df_s["Region"], df_s["Energy_Joules"], color="steelblue", edgecolor="black")
plt.yscale("log")
plt.title("Q3: Earthquake Energy Released (Joules, Log Scale)")
plt.ylabel("Energy (Joules) [log10]")
plt.grid(axis="y", which="both", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_energy_log.png"), dpi=150)
plt.close()

print("=== Q3: Energy Released (Joules) ===")
print(df_s[["Event_ID", "Region", "Magnitude", "Energy_Joules"]].to_string(index=False))
