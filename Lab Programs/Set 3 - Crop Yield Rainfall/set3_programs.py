import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from statsmodels.nonparametric.smoothers_lowess import lowess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
df = pd.read_csv(os.path.join(BASE_DIR, "Crop_Yield_Data.csv"))

# ---------------------------------------------------------
# Question 1: Scatter (Rainfall vs Yield) + LOWESS
# ---------------------------------------------------------
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x="Rainfall_mm", y="Yield_t_ha", hue="Crop", style="Irrigation", s=120)
smoothed = lowess(df["Yield_t_ha"], df["Rainfall_mm"], frac=0.75)
plt.plot(smoothed[:, 0], smoothed[:, 1], color="black", linestyle="--", linewidth=2, label="LOWESS")
plt.title("Q1: Rainfall vs Crop Yield with LOWESS Curve")
plt.xlabel("Rainfall (mm)")
plt.ylabel("Yield (t/ha)")
plt.legend(bbox_to_anchor=(1.02, 1), loc="upper left")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q1_rainfall_yield_lowess.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 2: OLS + Dose-Response Curve (regplot)
# ---------------------------------------------------------
X = sm.add_constant(df["Fertilizer_kg_ha"])
model = sm.OLS(df["Yield_t_ha"], X).fit()
print("=== Q2: OLS Summary (Yield_t_ha ~ Fertilizer_kg_ha) ===")
print(f"Intercept: {model.params['const']:.4f}, Slope: {model.params['Fertilizer_kg_ha']:.4f}, R2: {model.rsquared:.4f}, p-value: {model.pvalues['Fertilizer_kg_ha']:.4f}")

plt.figure(figsize=(8, 5))
sns.regplot(data=df, x="Fertilizer_kg_ha", y="Yield_t_ha", ci=95, scatter_kws={"s": 90}, line_kws={"color": "darkred"})
plt.title("Q2: Fertilizer Dose-Response Curve (OLS with 95% CI)")
plt.xlabel("Fertilizer (kg/ha)")
plt.ylabel("Yield (t/ha)")
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q2_fertilizer_regplot.png"), dpi=150)
plt.close()

# ---------------------------------------------------------
# Question 3: Boxplot of Yield by Irrigation (showmeans=True)
# ---------------------------------------------------------
plt.figure(figsize=(6.5, 5))
sns.boxplot(
    data=df, x="Irrigation", y="Yield_t_ha", hue="Irrigation", palette="Set2", legend=False,
    showmeans=True, meanprops={"marker": "D", "markerfacecolor": "white", "markeredgecolor": "black", "markersize": 8}
)
plt.title("Q3: Crop Yield by Irrigation Status")
plt.xlabel("Irrigation")
plt.ylabel("Yield (t/ha)")
plt.grid(axis="y", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(BASE_DIR, "q3_yield_irrigation_boxplot.png"), dpi=150)
plt.close()

print("\n=== Q3: Yield Summary by Irrigation ===")
print(df.groupby("Irrigation")["Yield_t_ha"].agg(["count", "mean", "median", "min", "max"]))
