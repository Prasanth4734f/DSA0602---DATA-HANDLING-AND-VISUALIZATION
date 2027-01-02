import os
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "EV_Sales_State.csv"))
df["Total_Sales"] = df["Two_Wheeler"] + df["Three_Wheeler"] + df["Four_Wheeler"]

# ---------------------------------------------------------
# Question 1: Stacked Bar Chart Sorted by Total Sales
# ---------------------------------------------------------
df_s = df.sort_values("Total_Sales", ascending=False)
df_s.set_index("State")[["Two_Wheeler", "Three_Wheeler", "Four_Wheeler"]].plot(
    kind="bar", stacked=True, figsize=(9, 5), edgecolor="black"
)
plt.title("Q1: EV Sales by State & Vehicle Type (Sorted)")
plt.ylabel("Units Sold")
plt.xticks(rotation=20)
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_ev_sales_stacked.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: EV Penetration (%) by State (YlGn Quantile-style Bar)
# ---------------------------------------------------------
df_p = df.sort_values("EV_Penetration_pct")
cmap = plt.get_cmap("YlGn")
norm = (df_p["EV_Penetration_pct"] - df_p["EV_Penetration_pct"].min()) / (df_p["EV_Penetration_pct"].max() - df_p["EV_Penetration_pct"].min())
plt.figure(figsize=(8, 4.5))
plt.barh(df_p["State"], df_p["EV_Penetration_pct"], color=[cmap(0.25 + 0.7 * v) for v in norm], edgecolor="black")
plt.title("Q2: EV Penetration (%) by State (YlGn Scale)")
plt.xlabel("EV Penetration (%)")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_ev_penetration_ylgn.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Charging Stations vs Total EV Sales (Log-Log)
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
plt.scatter(df["Total_Sales"], df["Charging_Stations"], s=110, color="darkorange", edgecolors="black")
for _, r in df.iterrows():
    plt.annotate(r["State"], (r["Total_Sales"], r["Charging_Stations"]), textcoords="offset points", xytext=(6, 4), fontsize=9)
plt.xscale("log")
plt.yscale("log")
plt.title("Q3: Total EV Sales vs Charging Stations (Log-Log)")
plt.xlabel("Total EV Sales [log]")
plt.ylabel("Charging Stations [log]")
plt.grid(True, which="both", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_charging_vs_sales_log.png"), dpi=150)
plt.close()

print("=== Q1: Total EV Sales by State ===")
print(df_s[["State", "Total_Sales", "EV_Penetration_pct"]].to_string(index=False))
