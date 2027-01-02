import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Startup_Funding.csv"))

# ---------------------------------------------------------
# Question 1: Bar Chart vs Dot Plot on log10 Axis
# ---------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
ax1.bar(df["Startup_ID"], df["Amount_USD_Mn"], color="steelblue", edgecolor="black")
ax1.set_yscale("log")
ax1.set_title("Bar Chart (Log10) — Breaks Proportional Ink")
ax1.set_ylabel("Funding Amount (USD Mn) [log10]")
ax1.grid(axis="y", which="both", linestyle="--", alpha=0.4)

ax2.scatter(df["Startup_ID"], df["Amount_USD_Mn"], s=110, color="darkorange", edgecolors="black")
ax2.set_yscale("log")
ax2.set_title("Dot Plot (Log10) — Preserves Position Encoding")
ax2.set_ylabel("Funding Amount (USD Mn) [log10]")
ax2.grid(axis="y", which="both", linestyle="--", alpha=0.4)

fig.suptitle("Q1: Startup Funding (Log10 Scale)", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_bar_vs_dot_log.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 2: Bubble Chart (Employees vs Valuation, log y)
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df, x="Employees", y="Valuation_USD_Mn",
    size="Amount_USD_Mn", hue="Sector", sizes=(80, 600), alpha=0.85, edgecolor="black"
)
for _, r in df.iterrows():
    plt.annotate(r["Startup_ID"], (r["Employees"], r["Valuation_USD_Mn"]), textcoords="offset points", xytext=(6, 4))
plt.yscale("log")
plt.title("Q2: Employees vs Valuation (Size = Funding, Log Y)")
plt.xlabel("Employees")
plt.ylabel("Valuation (USD Mn) [log]")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.grid(True, which="both", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_employees_valuation_bubble.png"), dpi=150)
plt.close()

df["Val_per_Emp"] = df["Valuation_USD_Mn"] / df["Employees"]
print("=== Q2: Valuation per Employee (USD Mn / Emp) ===")
print(df[["Startup_ID", "Sector", "Employees", "Valuation_USD_Mn", "Val_per_Emp"]].sort_values("Val_per_Emp", ascending=False).to_string(index=False))

# ---------------------------------------------------------
# Question 3: Plotly Sunburst (Funding_Round -> Sector)
# ---------------------------------------------------------
fig = px.sunburst(df, path=["Funding_Round", "Sector"], values="Amount_USD_Mn", title="Q3: Startup Funding by Round & Sector")
fig.write_html(os.path.join(BASE_DIR, "q3_funding_sunburst.html"))
