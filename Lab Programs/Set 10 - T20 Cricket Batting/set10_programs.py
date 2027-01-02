import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pywaffle import Waffle

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "T20_Batting_Stats.csv"))

# ---------------------------------------------------------
# Question 1: Grouped Bar Chart (Fours & Sixes) with numpy offsets
# ---------------------------------------------------------
df["Boundary_Share_pct"] = ((4 * df["Fours"] + 6 * df["Sixes"]) / df["Runs"]) * 100
print("=== Q1: Boundary Share (%) ===")
print(df[["Player_ID", "Role", "Runs", "Fours", "Sixes", "Boundary_Share_pct"]].sort_values("Boundary_Share_pct", ascending=False).to_string(index=False))

x = np.arange(len(df))
width = 0.35
plt.figure(figsize=(8.5, 5))
plt.bar(x - width / 2, df["Fours"], width, label="Fours", color="steelblue", edgecolor="black")
plt.bar(x + width / 2, df["Sixes"], width, label="Sixes", color="darkorange", edgecolor="black")
plt.xticks(x, df["Player_ID"])
plt.xlabel("Player ID")
plt.ylabel("Count")
plt.title("Q1: Fours vs Sixes by Player")
plt.legend()
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_fours_sixes_grouped.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: 10x10 Waffle Chart for P03 Boundary Share
# ---------------------------------------------------------
p03 = df[df["Player_ID"] == "P03"].iloc[0]
b_pct = round(((4 * p03["Fours"] + 6 * p03["Sixes"]) / p03["Runs"]) * 100)
other_pct = 100 - b_pct

fig = plt.figure(
    FigureClass=Waffle,
    rows=10,
    columns=10,
    values={"Boundary Runs": b_pct, "Running / Other": other_pct},
    colors=["#e74c3c", "#bdc3c7"],
    title={"label": f"Q2: P03 Boundary Run Share ({b_pct}%)", "loc": "center"},
    legend={"loc": "lower center", "bbox_to_anchor": (0.5, -0.15), "ncol": 2},
    figsize=(6, 6),
)
plt.savefig(os.path.join(BASE_DIR, "q2_p03_waffle.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 3: Balls_Faced vs Runs (Size=Sixes, Highlight SR > 145)
# ---------------------------------------------------------
plt.figure(figsize=(8.5, 5.5))
low_sr = df[df["Strike_Rate"] <= 145]
high_sr = df[df["Strike_Rate"] > 145]

plt.scatter(low_sr["Balls_Faced"], low_sr["Runs"], s=low_sr["Sixes"] * 12, color="grey", alpha=0.75, edgecolors="black", label="SR <= 145")
plt.scatter(high_sr["Balls_Faced"], high_sr["Runs"], s=high_sr["Sixes"] * 12, color="crimson", alpha=0.85, edgecolors="black", label="SR > 145")

for _, row in df.iterrows():
    plt.annotate(
        f"{row['Player_ID']} (SR {row['Strike_Rate']})",
        (row["Balls_Faced"], row["Runs"]),
        textcoords="offset points", xytext=(6, 6), fontsize=9
    )

plt.title("Q3: Balls Faced vs Runs (Size = Sixes, Highlight = SR > 145)")
plt.xlabel("Balls Faced")
plt.ylabel("Runs")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_balls_runs_highlight.png"), dpi=150)
plt.close()
