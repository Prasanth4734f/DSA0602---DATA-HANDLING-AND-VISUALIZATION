import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Logistics_Shipments.csv"))

# ---------------------------------------------------------
# Question 1: Plotly Sankey Diagram (Origin -> Mode -> Destination)
# ---------------------------------------------------------
origins = [f"Origin: {x}" for x in df["Origin_Hub"].unique()]
modes = [f"Mode: {x}" for x in df["Mode"].unique()]
dests = [f"Dest: {x}" for x in df["Destination"].unique()]
labels = origins + modes + dests
idx = {l: i for i, l in enumerate(labels)}

sources, targets, values = [], [], []
for _, r in df.iterrows():
    sources.append(idx[f"Origin: {r['Origin_Hub']}"])
    targets.append(idx[f"Mode: {r['Mode']}"])
    values.append(r["Weight_kg"])
    sources.append(idx[f"Mode: {r['Mode']}"])
    targets.append(idx[f"Dest: {r['Destination']}"])
    values.append(r["Weight_kg"])

fig = go.Figure(data=[go.Sankey(
    node=dict(pad=15, thickness=20, label=labels),
    link=dict(source=sources, target=targets, value=values)
)])
fig.update_layout(title_text="Q1: Shipment Weight Flow (Origin -> Mode -> Destination)")
fig.write_html(os.path.join(BASE_DIR, "q1_sankey_flow.html"))

# ---------------------------------------------------------
# Question 2: Distance vs Transit_Days (hue='Mode', style='On_Time')
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Distance_km", y="Transit_Days", hue="Mode", style="On_Time", s=130)
plt.title("Q2: Distance vs Transit Days by Mode & On-Time Status")
plt.xlabel("Distance (km)")
plt.ylabel("Transit Days")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_distance_transit.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: 100% Stacked Bar Chart of On_Time by Mode
# ---------------------------------------------------------
ct = pd.crosstab(df["Mode"], df["On_Time"], normalize="index") * 100
ax = ct.plot(kind="bar", stacked=True, figsize=(7.5, 4.5), color=["#d62728", "#2ca02c"], edgecolor="black")
for i, mode in enumerate(ct.index):
    yes_pct = ct.loc[mode, "Yes"] if "Yes" in ct.columns else 0
    ax.text(i, 50, f"On-Time:\n{yes_pct:.1f}%", ha="center", va="center", color="white", fontweight="bold")
plt.title("Q3: On-Time Delivery Rate (%) by Mode")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_ontime_stacked.png"), dpi=150)
plt.close()

print("=== Q3: On-Time Rate (%) by Mode ===")
print(ct)
