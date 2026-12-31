import os
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "UPI_Transactions_Quarterly.csv"))
df["Period"] = df["Quarter"] + " " + df["Year"].astype(str)
df["Date"] = pd.PeriodIndex(df["Year"].astype(str) + df["Quarter"], freq="Q").to_timestamp()
ts = df.set_index("Date")["Txn_Volume_Mn"]

# ---------------------------------------------------------
# Question 1: Seasonal Decomposition (period=4)
# ---------------------------------------------------------
decomp = seasonal_decompose(ts, model="additive", period=4)
fig = decomp.plot()
fig.set_size_inches(10, 7)
fig.suptitle("Q1: Seasonal Decomposition of UPI Transaction Volume (Mn)", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_seasonal_decompose.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 2: Linear vs Log Axis + QoQ Growth (%)
# ---------------------------------------------------------
df["QoQ_Growth_pct"] = df["Txn_Volume_Mn"].pct_change() * 100
print("=== Q2: Quarter-on-Quarter Growth (%) ===")
print(df[["Period", "Txn_Volume_Mn", "QoQ_Growth_pct"]].to_string(index=False))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
ax1.plot(df["Period"], df["Txn_Volume_Mn"], marker="o", color="steelblue")
ax1.set_title("Linear Axis")
ax1.set_ylabel("Txn Volume (Mn)")
ax1.tick_params(axis="x", rotation=45)
ax1.grid(True, linestyle="--", alpha=0.4)

ax2.plot(df["Period"], df["Txn_Volume_Mn"], marker="o", color="darkorange")
ax2.set_yscale("log")
ax2.set_title("Logarithmic Axis")
ax2.set_ylabel("Txn Volume (Mn) [log]")
ax2.tick_params(axis="x", rotation=45)
ax2.grid(True, which="both", linestyle="--", alpha=0.4)

fig.suptitle("Q2: UPI Volume — Linear vs Log Scale", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_linear_vs_log.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 3: 100% Stacked Area Chart (P2P vs P2M)
# ---------------------------------------------------------
plt.figure(figsize=(10, 5))
plt.stackplot(
    df["Period"], df["P2P_Share_pct"], df["P2M_Share_pct"],
    labels=["P2P Share (%)", "P2M Share (%)"],
    colors=["#4c72b0", "#55a868"], alpha=0.85
)
plt.title("Q3: P2P vs P2M Share (%) Over Quarters")
plt.xlabel("Quarter")
plt.ylabel("Share (%)")
plt.ylim(0, 100)
plt.xticks(rotation=45)
plt.legend(loc="upper right")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_p2p_p2m_stackplot.png"), dpi=150)
plt.close()
