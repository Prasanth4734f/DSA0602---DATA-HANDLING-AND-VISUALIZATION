# Set 8: Solar Power Plant Generation — Questions

**Dataset:** `Solar_Plant_Generation.csv`

1. Using Python, calculate inverter efficiency (`AC_Power_kW / DC_Power_kW × 100`) and draw a grouped bar chart of efficiency by `Date` and `Plant` with `seaborn.barplot(hue='Plant')`. Comment on any drop in efficiency.
2. Using Python, fit an OLS regression of `AC_Power_kW` on `Irradiance_W_m2` with `statsmodels` and use `get_prediction().summary_frame()` to plot both the 95% confidence band and the 95% prediction band. Explain the difference between them.
3. Using Python, plot `Module_Temp_C` and `Ambient_Temp_C` over the three days for each plant as a line chart, and place direct text labels at the line ends instead of a legend.
4. Import `Solar_Plant_Generation.csv` into Tableau. Create a line chart of daily `AC_Power_kW` by `Plant` and a scatter plot of `Cloud_Cover_pct` against `AC_Power_kW`. Add a `Plant` filter and a highlight action between the two charts. Build a dashboard and explain the effect of clouds.
