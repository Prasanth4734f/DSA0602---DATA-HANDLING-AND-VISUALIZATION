import os
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Influencer_Campaign.csv"))

# ---------------------------------------------------------
# Question 1: Engagement Rate Dot Plot
# ---------------------------------------------------------
df["Engagement_Rate_pct"] = ((df["Likes"] + df["Comments"] + df["Shares"]) / (df["Followers_K"] * 1000)) * 100
df_sorted = df.sort_values("Engagement_Rate_pct", ascending=True)

plt.figure(figsize=(8, 4.5))
plt.hlines(y=df_sorted["Post_ID"] + " (" + df_sorted["Platform"] + ")", xmin=0, xmax=df_sorted["Engagement_Rate_pct"], color="grey", linestyles="--")
plt.plot(df_sorted["Engagement_Rate_pct"], df_sorted["Post_ID"] + " (" + df_sorted["Platform"] + ")", "o", markersize=9, color="teal")
for _, r in df_sorted.iterrows():
    plt.text(r["Engagement_Rate_pct"] + 0.15, r["Post_ID"] + " (" + r["Platform"] + ")", f"{r['Engagement_Rate_pct']:.2f}%", va="center")
plt.xlim(0, df_sorted["Engagement_Rate_pct"].max() + 1.5)
plt.xlabel("Engagement Rate (%)")
plt.title("Q1: Engagement Rate (%) by Post")
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_engagement_dotplot.png"), dpi=150)
plt.close()

print("=== Q1: Engagement Rate (%) ===")
print(df[["Post_ID", "Platform", "Content_Type", "Engagement_Rate_pct"]].sort_values("Engagement_Rate_pct", ascending=False).to_string(index=False))

# ---------------------------------------------------------
# Question 2: 100% Stacked Bar Chart (Likes, Comments, Shares by Platform)
# ---------------------------------------------------------
plat = df.groupby("Platform")[["Likes", "Comments", "Shares"]].sum()
plat_pct = plat.div(plat.sum(axis=1), axis=0) * 100
plat_pct.plot(kind="bar", stacked=True, figsize=(8, 5), color=["#4c72b0", "#dd8452", "#55a868"], edgecolor="black")
plt.title("Q2: Interaction Share (%) by Platform")
plt.ylabel("Percentage (%)")
plt.xticks(rotation=0)
plt.legend(loc="upper right")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_platform_stacked_bar.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Plotly Bubble Chart (Followers_K log_x vs Likes)
# ---------------------------------------------------------
fig = px.scatter(
    df, x="Followers_K", y="Likes", size="Shares", color="Platform",
    log_x=True, hover_name="Post_ID", title="Q3: Followers (K, log) vs Likes (Size = Shares)"
)
fig.write_html(os.path.join(BASE_DIR, "q3_bubble_chart.html"))
