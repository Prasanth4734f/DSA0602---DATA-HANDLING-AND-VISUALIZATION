import os
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Movie_Performance.csv"))

# ---------------------------------------------------------
# Question 1: Diverging Horizontal Bar Chart of ROI vs Average ROI
# ---------------------------------------------------------
df["ROI"] = (df["Box_Office_Cr"] - df["Budget_Cr"]) / df["Budget_Cr"]
avg_roi = df["ROI"].mean()
df["ROI_Diff"] = df["ROI"] - avg_roi
df_sorted = df.sort_values("ROI_Diff")
colors = ["#2ca02c" if v >= 0 else "#d62728" for v in df_sorted["ROI_Diff"]]

plt.figure(figsize=(8.5, 4.5))
plt.barh(df_sorted["Movie_ID"] + " (" + df_sorted["Language"] + ")", df_sorted["ROI_Diff"], color=colors, edgecolor="black")
plt.axvline(0, color="black", linewidth=1.2)
plt.title(f"Q1: ROI Relative to Average ROI ({avg_roi:.2f})")
plt.xlabel("ROI - Average ROI")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_roi_diverging_bar.png"), dpi=150)
plt.close()

print("=== Q1: ROI Summary ===")
print(df[["Movie_ID", "Language", "Budget_Cr", "Box_Office_Cr", "ROI"]].sort_values("ROI", ascending=False).to_string(index=False))

# ---------------------------------------------------------
# Question 2: Budget vs Box Office on Log-Log Axes + y=x Line
# ---------------------------------------------------------
plt.figure(figsize=(7, 5.5))
plt.scatter(df["Budget_Cr"], df["Box_Office_Cr"], s=100, color="steelblue", edgecolors="black")
for _, r in df.iterrows():
    plt.annotate(r["Movie_ID"], (r["Budget_Cr"], r["Box_Office_Cr"]), textcoords="offset points", xytext=(6, 4))
lims = [10, 500]
plt.plot(lims, lims, "r--", linewidth=1.5, label="Break-even (y = x)")
plt.xscale("log")
plt.yscale("log")
plt.xlim(lims)
plt.ylim(lims)
plt.title("Q2: Budget vs Box Office (Log-Log)")
plt.xlabel("Budget (Cr) [log]")
plt.ylabel("Box Office (Cr) [log]")
plt.legend()
plt.grid(True, which="both", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_budget_boxoffice_loglog.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Treemap of Box_Office_Cr by Language and Genre
# ---------------------------------------------------------
fig = px.treemap(df, path=["Language", "Genre"], values="Box_Office_Cr", title="Q3: Box Office (Cr) by Language and Genre")
fig.write_html(os.path.join(BASE_DIR, "q3_treemap.html"))
