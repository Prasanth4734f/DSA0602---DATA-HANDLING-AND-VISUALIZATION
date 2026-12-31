import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Network_Intrusion_Logs.csv"))

# ---------------------------------------------------------
# Question 1: Packets vs Bytes_KB on log10 axes
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Packets", y="Bytes_KB", hue="Attack_Type", s=120)
plt.xscale("log")
plt.yscale("log")
plt.title("Q1: Packets vs Bytes (KB) on Log10 Axes")
plt.xlabel("Packets [log10]")
plt.ylabel("Bytes (KB) [log10]")
plt.grid(True, which="both", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_packets_bytes_log.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: NetworkX Graph (Attack_Type -> Detected_By)
# ---------------------------------------------------------
G = nx.Graph()
for _, r in df.iterrows():
    G.add_edge(r["Attack_Type"], r["Detected_By"], weight=r["Severity"])

pos = nx.spring_layout(G, seed=42)
weights = [G[u][v]["weight"] for u, v in G.edges()]

plt.figure(figsize=(8, 5.5))
nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=2000, font_size=9, width=weights, edge_color="crimson")
plt.title("Q2: Attack Type to Defence Layer Network (Width = Severity)")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_network_graph.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Pivot Table Heatmap (Attack_Type x Target_Server)
# ---------------------------------------------------------
piv = df.pivot_table(index="Attack_Type", columns="Target_Server", values="Severity", aggfunc="mean")
plt.figure(figsize=(7, 4.5))
sns.heatmap(piv, annot=True, fmt=".1f", cmap="Reds", linewidths=0.5)
plt.title("Q3: Mean Severity (Attack Type x Target Server)")
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_severity_heatmap.png"), dpi=150)
plt.close()

print("=== Q3: Mean Severity by Target Server ===")
print(df.groupby("Target_Server")["Severity"].mean().sort_values(ascending=False))
