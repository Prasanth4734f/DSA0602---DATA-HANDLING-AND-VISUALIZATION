import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Library_Circulation.csv"))

# ---------------------------------------------------------
# Question 1: Grouped vs Stacked Bar Chart (Subject x Format)
# ---------------------------------------------------------
piv = df.pivot_table(index="Subject", columns="Format", values="Issues_Per_Month", aggfunc="sum", fill_value=0)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
piv.plot(kind="bar", ax=ax1, edgecolor="black")
ax1.set_title("Grouped Bar Chart")
ax1.set_ylabel("Issues Per Month")
ax1.tick_params(axis="x", rotation=15)

piv.plot(kind="bar", stacked=True, ax=ax2, edgecolor="black")
ax2.set_title("Stacked Bar Chart")
ax2.tick_params(axis="x", rotation=15)

fig.suptitle("Q1: Issues Per Month by Subject and Format", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_grouped_vs_stacked.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 2: Dumbbell Chart (AI & Data Science: Print vs eBook)
# ---------------------------------------------------------
sub = piv.loc[["AI", "Data Science"]]
plt.figure(figsize=(8, 4))
plt.hlines(y=sub.index, xmin=sub["Print"], xmax=sub["eBook"], color="grey", linewidth=2.5)
plt.scatter(sub["Print"], sub.index, color="steelblue", s=120, label="Print", zorder=3)
plt.scatter(sub["eBook"], sub.index, color="darkorange", s=120, label="eBook", zorder=3)
plt.title("Q2: Print vs eBook Issues (Dumbbell Chart)")
plt.xlabel("Issues Per Month")
plt.legend()
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_dumbbell_print_ebook.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Monthly Issues by Format + Peak Annotation
# ---------------------------------------------------------
m_piv = df.pivot_table(index="Month", columns="Format", values="Issues_Per_Month", aggfunc="sum").reindex(["Jan", "Feb", "Mar"])
plt.figure(figsize=(8, 4.5))
for col in m_piv.columns:
    plt.plot(m_piv.index, m_piv[col], marker="o", linewidth=2, label=col)
plt.annotate("Peak: eBook (104 in Feb)", xy=("Feb", 104), xytext=("Feb", 85),
             arrowprops=dict(arrowstyle="->", color="black"), fontweight="bold")
plt.title("Q3: Monthly Circulation by Format")
plt.ylabel("Issues Per Month")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_monthly_circulation.png"), dpi=150)
plt.close()
print("=== Q1: Issues by Subject & Format ===")
print(piv)
