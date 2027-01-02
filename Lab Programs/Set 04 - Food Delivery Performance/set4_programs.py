import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Food_Delivery_Orders.csv"))

# ---------------------------------------------------------
# Question 1: Three Histograms (Bin widths 5, 10, 15 min)
# ---------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(14, 4.5), sharey=True)
for ax, bw in zip(axes, [5, 10, 15]):
    bins = np.arange(20, 60 + bw, bw)
    ax.hist(df["Delivery_Time_min"], bins=bins, color="teal", edgecolor="black", alpha=0.8)
    ax.set_title(f"Bin Width = {bw} min")
    ax.set_xlabel("Delivery Time (min)")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
axes[0].set_ylabel("Frequency")
fig.suptitle("Q1: Delivery Time Distribution Across Bin Widths", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_delivery_histograms.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 2: Bubble Chart + Regression Line (polyfit)
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sc = plt.scatter(
    df["Distance_km"], df["Delivery_Time_min"],
    s=df["Order_Value_Rs"] * 0.6,
    c=df["Rating"], cmap="viridis", alpha=0.85, edgecolors="black"
)
cbar = plt.colorbar(sc)
cbar.set_label("Rating")

m, b = np.polyfit(df["Distance_km"], df["Delivery_Time_min"], 1)
x_line = np.linspace(df["Distance_km"].min(), df["Distance_km"].max(), 50)
plt.plot(x_line, m * x_line + b, color="red", linestyle="--", linewidth=2, label=f"Fit: y={m:.2f}x+{b:.2f}")
plt.title("Q2: Distance vs Delivery Time (Size=Order Value, Color=Rating)")
plt.xlabel("Distance (km)")
plt.ylabel("Delivery Time (min)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_bubble_regression.png"), dpi=150)
plt.close()

print(f"=== Q2: Regression Fit ===\nSlope: {m:.2f} min/km, Intercept: {b:.2f} min")

# ---------------------------------------------------------
# Question 3: Stacked Bar Chart (Prep_Time + Travel_Time)
# ---------------------------------------------------------
df["Travel_Time_min"] = df["Delivery_Time_min"] - df["Prep_Time_min"]
ax = df.set_index("Order_ID")[["Prep_Time_min", "Travel_Time_min"]].plot(
    kind="bar", stacked=True, figsize=(8, 5), color=["#4c72b0", "#dd8452"], edgecolor="black"
)
plt.title("Q3: Preparation Time vs Travel Time by Order")
plt.xlabel("Order ID")
plt.ylabel("Time (min)")
plt.xticks(rotation=0)
plt.legend(["Prep Time", "Travel Time"])
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_prep_travel_stacked.png"), dpi=150)
plt.close()

print("\n=== Q3: Travel Time by Order (Sorted) ===")
print(df[["Order_ID", "City", "Distance_km", "Prep_Time_min", "Travel_Time_min", "Delivery_Time_min"]].sort_values("Travel_Time_min", ascending=False))
