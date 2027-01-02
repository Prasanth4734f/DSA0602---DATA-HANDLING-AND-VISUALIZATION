import os
import pandas as pd
import matplotlib.pyplot as plt
import folium

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "River_Water_Quality.csv"))

# ---------------------------------------------------------
# Question 1: Coliform_MPN Linear vs Log10
# ---------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4.5))
ax1.bar(df["River"], df["Coliform_MPN"], color="steelblue", edgecolor="black")
ax1.set_title("Linear Scale")
ax1.set_ylabel("Coliform (MPN)")
ax1.tick_params(axis="x", rotation=25)
ax1.grid(axis="y", linestyle="--", alpha=0.4)

ax2.bar(df["River"], df["Coliform_MPN"], color="darkorange", edgecolor="black")
ax2.set_yscale("log")
ax2.set_title("Log10 Scale")
ax2.set_ylabel("Coliform (MPN) [log10]")
ax2.tick_params(axis="x", rotation=25)
ax2.grid(axis="y", which="both", linestyle="--", alpha=0.4)

fig.suptitle("Q1: Coliform MPN by River (Linear vs Log10)", y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_coliform_linear_vs_log.png"), dpi=150, bbox_inches="tight")
plt.close()

# ---------------------------------------------------------
# Question 2: Interactive Folium Map
# ---------------------------------------------------------
m = folium.Map(location=[df["Latitude"].mean(), df["Longitude"].mean()], zoom_start=5)
for _, r in df.iterrows():
    if r["DO_mg_L"] >= 6:
        col, cat = "green", "Good"
    elif r["DO_mg_L"] >= 4:
        col, cat = "orange", "Moderate"
    else:
        col, cat = "red", "Poor"
    popup_html = (
        f"<b>{r['River']} ({r['Site_ID']})</b><br>"
        f"Season: {r['Season']}<br>pH: {r['pH']}<br>"
        f"DO: {r['DO_mg_L']} mg/L ({cat})<br>"
        f"BOD: {r['BOD_mg_L']} mg/L<br>Coliform: {r['Coliform_MPN']} MPN"
    )
    folium.CircleMarker(
        location=[r["Latitude"], r["Longitude"]], radius=9,
        color=col, fill=True, fill_color=col, fill_opacity=0.8,
        popup=folium.Popup(popup_html, max_width=250)
    ).add_to(m)
m.save(os.path.join(BASE_DIR, "q2_river_map.html"))

# ---------------------------------------------------------
# Question 3: BOD vs DO with axhspan (BOD > 3 mg/L)
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.5, 5))
ax.scatter(df["DO_mg_L"], df["BOD_mg_L"], s=110, color="navy", zorder=3)
for _, r in df.iterrows():
    ax.annotate(r["River"], (r["DO_mg_L"], r["BOD_mg_L"]), textcoords="offset points", xytext=(6, 4))
ax.axhspan(3, df["BOD_mg_L"].max() + 2, color="red", alpha=0.15, label="BOD > 3 mg/L (Polluted)")
ax.set_title("Q3: Dissolved Oxygen (DO) vs BOD")
ax.set_xlabel("DO (mg/L)")
ax.set_ylabel("BOD (mg/L)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_bod_vs_do.png"), dpi=150)
plt.close()

print("=== Q3: Most Polluted Site ===")
print(df.sort_values("BOD_mg_L", ascending=False).head(1)[["Site_ID", "River", "DO_mg_L", "BOD_mg_L", "Coliform_MPN"]].to_string(index=False))
