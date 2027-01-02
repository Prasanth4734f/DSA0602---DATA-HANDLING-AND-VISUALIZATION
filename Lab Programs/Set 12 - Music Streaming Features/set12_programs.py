import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Music_Streaming_Tracks.csv"))
features = ["Tempo_BPM", "Energy", "Danceability", "Valence", "Duration_sec"]

# ---------------------------------------------------------
# Question 1: StandardScaler + PCA Biplot
# ---------------------------------------------------------
X_scaled = StandardScaler().fit_transform(df[features])
pca = PCA(n_components=2)
scores = pca.fit_transform(X_scaled)
loadings = pca.components_.T * np.sqrt(pca.explained_variance_)

plt.figure(figsize=(8, 6))
plt.scatter(scores[:, 0], scores[:, 1], s=100, color="steelblue", edgecolors="black")
for i, txt in enumerate(df["Genre"]):
    plt.annotate(txt, (scores[i, 0], scores[i, 1]), textcoords="offset points", xytext=(6, 4))

for i, feat in enumerate(features):
    plt.arrow(0, 0, loadings[i, 0] * 1.5, loadings[i, 1] * 1.5, color="crimson", alpha=0.8, head_width=0.08)
    plt.text(loadings[i, 0] * 1.65, loadings[i, 1] * 1.65, feat, color="crimson", fontsize=9, fontweight="bold")

plt.axhline(0, color="grey", linestyle="--", linewidth=0.8)
plt.axvline(0, color="grey", linestyle="--", linewidth=0.8)
plt.title(f"Q1: PCA Biplot (PC1: {pca.explained_variance_ratio_[0]*100:.1f}%, PC2: {pca.explained_variance_ratio_[1]*100:.1f}%)")
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_pca_biplot.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: Radar Chart (Pop, Rock, Classical)
# ---------------------------------------------------------
radar_cols = ["Energy", "Danceability", "Valence"]
angles = np.linspace(0, 2 * np.pi, len(radar_cols), endpoint=False).tolist()
angles += angles[:1]

fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
for genre in ["Pop", "Rock", "Classical"]:
    vals = df[df["Genre"] == genre][radar_cols].iloc[0].tolist()
    vals += vals[:1]
    ax.plot(angles, vals, linewidth=2, label=genre)
    ax.fill(angles, vals, alpha=0.15)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(radar_cols)
ax.set_ylim(0, 1.0)
ax.set_title("Q2: Audio Feature Profiles (Pop vs Rock vs Classical)", pad=20)
ax.legend(loc="upper right", bbox_to_anchor=(1.2, 1.1))
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_radar_chart.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 3: Horizontal Lollipop Chart of Streams_Mn
# ---------------------------------------------------------
df_sorted = df.sort_values("Streams_Mn", ascending=True)
palette = sns.color_palette("Set2", n_colors=len(df_sorted))

plt.figure(figsize=(8, 4.5))
plt.hlines(y=df_sorted["Genre"], xmin=0, xmax=df_sorted["Streams_Mn"], color="grey", linewidth=2)
plt.scatter(df_sorted["Streams_Mn"], df_sorted["Genre"], color=palette, s=120, edgecolors="black", zorder=3)
for _, r in df_sorted.iterrows():
    plt.text(r["Streams_Mn"] + 8, r["Genre"], f"{r['Streams_Mn']}M", va="center")
plt.xlim(0, df_sorted["Streams_Mn"].max() + 60)
plt.xlabel("Streams (Millions)")
plt.title("Q3: Streams (Mn) by Genre (Lollipop Chart)")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_streams_lollipop.png"), dpi=150)
plt.close()

print("=== Q3: Streams Sorted (High to Low) ===")
print(df[["Track_ID", "Genre", "Energy", "Danceability", "Streams_Mn"]].sort_values("Streams_Mn", ascending=False).to_string(index=False))
