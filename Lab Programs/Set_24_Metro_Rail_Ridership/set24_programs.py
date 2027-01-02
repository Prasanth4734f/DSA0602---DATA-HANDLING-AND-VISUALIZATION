import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Metro_Ridership.csv"))

# ---------------------------------------------------------
# Question 1: Entries & Exits by Hour (relplot col='Station')
# ---------------------------------------------------------
df_long = df.melt(id_vars=["Station", "Line", "Hour", "Avg_Wait_min", "Day_Type"], value_vars=["Entries", "Exits"], var_name="Flow", value_name="Count")
g = sns.relplot(data=df_long, x="Hour", y="Count", hue="Flow", col="Station", kind="line", marker="o", height=4, aspect=1.0)
g.fig.suptitle("Q1: Entries & Exits by Hour and Station", y=1.04)
g.savefig(os.path.join(BASE_DIR, "q1_entries_exits_relplot.png"), dpi=150, bbox_inches="tight")
plt.close("all")

# ---------------------------------------------------------
# Question 2: Heatmap of Entries (Station x Hour) with 'cividis'
# ---------------------------------------------------------
piv = df.pivot_table(index="Station", columns="Hour", values="Entries", aggfunc="sum", fill_value=0)
plt.figure(figsize=(7, 4.5))
sns.heatmap(piv, annot=True, fmt="d", cmap="cividis", linewidths=0.5)
plt.title("Q2: Metro Entries Heatmap (Cividis)")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_entries_heatmap.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Diverging Horizontal Bar Chart of Net Flow (Entries - Exits)
# ---------------------------------------------------------
df["Net_Flow"] = df["Entries"] - df["Exits"]
df["Label"] = df["Station"] + " (" + df["Hour"].astype(str) + ":00)"
df_s = df.sort_values("Net_Flow")
colors = ["#2ca02c" if v >= 0 else "#d62728" for v in df_s["Net_Flow"]]

plt.figure(figsize=(8, 4.5))
plt.barh(df_s["Label"], df_s["Net_Flow"], color=colors, edgecolor="black")
plt.axvline(0, color="black", linewidth=1.2)
plt.title("Q3: Net Flow (Entries - Exits)")
plt.xlabel("Net Flow")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_net_flow_diverging.png"), dpi=150)
plt.close()

print("=== Q3: Net Flow Summary ===")
print(df[["Station", "Hour", "Entries", "Exits", "Net_Flow"]].to_string(index=False))
