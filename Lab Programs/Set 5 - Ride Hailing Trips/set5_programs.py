import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Ride_Hailing_Trips.csv"))

# ---------------------------------------------------------
# Question 1: Lollipop Chart of Average Fare per km by Vehicle_Type
# ---------------------------------------------------------
df["Fare_per_km"] = df["Fare_Rs"] / df["Distance_km"]
avg_fare = df.groupby("Vehicle_Type")["Fare_per_km"].mean().sort_values(ascending=True)

plt.figure(figsize=(8, 4.5))
plt.hlines(y=avg_fare.index, xmin=0, xmax=avg_fare.values, color="steelblue", linewidth=2.5)
plt.plot(avg_fare.values, avg_fare.index, "o", markersize=10, color="navy")
for vtype, val in avg_fare.items():
    plt.text(val + 0.5, vtype, f"Rs {val:.2f}/km", va="center")
plt.xlim(0, avg_fare.max() + 6)
plt.xlabel("Average Fare per km (Rs)")
plt.ylabel("Vehicle Type")
plt.title("Q1: Average Fare per km by Vehicle Type (Lollipop Chart)")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_fare_lollipop.png"), dpi=150)
plt.close()

print("=== Q1: Average Fare per km (High to Low) ===")
print(avg_fare.sort_values(ascending=False))

# ---------------------------------------------------------
# Question 2: Distance vs Fare (Linear vs Log-Log)
# ---------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
ax1.scatter(df["Distance_km"], df["Fare_Rs"], s=90, color="darkcyan", edgecolors="black")
ax1.set_title("Linear Axes")
ax1.set_xlabel("Distance (km)")
ax1.set_ylabel("Fare (Rs)")
ax1.grid(True, linestyle="--", alpha=0.4)

ax2.scatter(df["Distance_km"], df["Fare_Rs"], s=90, color="darkorange", edgecolors="black")
ax2.set_xscale("log")
ax2.set_yscale("log")
ax2.set_title("Log-Log Axes")
ax2.set_xlabel("Distance (km) [log]")
ax2.set_ylabel("Fare (Rs) [log]")
ax2.grid(True, which="both", linestyle="--", alpha=0.4)

fig.suptitle("Q2: Distance vs Fare (Linear vs Log-Log)", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_linear_vs_loglog.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 3: Surge Multiplier by Pickup Hour (Highlight > 1.4)
# ---------------------------------------------------------
df_sorted = df.sort_values("Pickup_Hour")
plt.figure(figsize=(8.5, 5))
plt.plot(df_sorted["Pickup_Hour"], df_sorted["Surge_Multiplier"], color="lightgrey", linewidth=2, zorder=1)

low_surge = df_sorted[df_sorted["Surge_Multiplier"] <= 1.4]
high_surge = df_sorted[df_sorted["Surge_Multiplier"] > 1.4]

plt.scatter(low_surge["Pickup_Hour"], low_surge["Surge_Multiplier"], color="grey", s=80, label="Surge <= 1.4", zorder=2)
plt.scatter(high_surge["Pickup_Hour"], high_surge["Surge_Multiplier"], color="crimson", s=110, label="Surge > 1.4", zorder=3)

max_row = df_sorted.loc[df_sorted["Surge_Multiplier"].idxmax()]
plt.annotate(
    f"Peak Surge: {max_row['Surge_Multiplier']}x ({max_row['Vehicle_Type']})",
    xy=(max_row["Pickup_Hour"], max_row["Surge_Multiplier"]),
    xytext=(max_row["Pickup_Hour"] - 5, max_row["Surge_Multiplier"] + 0.08),
    arrowprops=dict(arrowstyle="->", color="crimson", lw=1.5),
    fontsize=10, fontweight="bold", color="crimson"
)

plt.title("Q3: Surge Multiplier by Pickup Hour")
plt.xlabel("Pickup Hour (24h)")
plt.ylabel("Surge Multiplier")
plt.ylim(0.8, 2.05)
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_surge_highlight.png"), dpi=150)
plt.close()
