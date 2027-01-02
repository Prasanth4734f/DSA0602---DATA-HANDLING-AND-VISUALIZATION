import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Tech_Job_Postings.csv"))

# ---------------------------------------------------------
# Question 1: Horizontal Bar Chart (Highlight GenAI Engineer)
# ---------------------------------------------------------
df_s = df.sort_values("Salary_LPA")
colors = ["crimson" if r == "GenAI Engineer" else "lightgrey" for r in df_s["Role"]]

plt.figure(figsize=(8, 4.5))
plt.barh(df_s["Role"], df_s["Salary_LPA"], color=colors, edgecolor="black")
plt.title("Q1: Salary (LPA) by Role (GenAI Engineer Highlighted)")
plt.xlabel("Salary (LPA)")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_salary_highlight.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Experience vs Salary (Size = Applicants)
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
plt.scatter(df["Experience_yrs"], df["Salary_LPA"], s=df["Applicants"] * 0.6, color="steelblue", alpha=0.8, edgecolors="black")
for _, r in df.iterrows():
    plt.annotate(r["Role"], (r["Experience_yrs"], r["Salary_LPA"]), textcoords="offset points", xytext=(6, 4), fontsize=9)
plt.title("Q2: Experience vs Salary (Size = Applicants)")
plt.xlabel("Experience (years)")
plt.ylabel("Salary (LPA)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_exp_salary_bubble.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Work_Mode Share (Pie vs Bar)
# ---------------------------------------------------------
counts = df["Work_Mode"].value_counts()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5))
ax1.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
ax1.set_title("Pie Chart (Work Mode)")

ax2.bar(counts.index, counts.values, color="teal", edgecolor="black")
ax2.set_title("Bar Chart (Work Mode)")
ax2.set_ylabel("Count")
ax2.grid(axis="y", linestyle="--", alpha=0.4)

fig.suptitle("Q3: Work Mode Share — Pie vs Bar", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_workmode_pie_vs_bar.png"), dpi=150, bbox_inches="tight")
plt.close()

print("=== Q3: Work Mode Counts ===")
print(counts)
