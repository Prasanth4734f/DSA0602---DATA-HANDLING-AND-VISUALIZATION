# Set 3: Crop Yield and Rainfall Analysis — Questions

**Dataset:** `Crop_Yield_Data.csv`

1. Using Python, create a scatter plot of `Rainfall_mm` against `Yield_t_ha` with seaborn, using hue for `Crop` and style for `Irrigation`. Add a LOWESS smoothing curve (`statsmodels lowess`) and interpret the effect of rainfall on yield.
2. Using Python, fit a linear model of `Yield_t_ha` on `Fertilizer_kg_ha` with `statsmodels OLS` and plot it as a dose–response curve with a 95% confidence band using `seaborn.regplot()`. Discuss whether more fertilizer always leads to a higher yield.
3. Using Python, draw a boxplot of `Yield_t_ha` by `Irrigation` with `seaborn.boxplot(showmeans=True)` so that the group mean is marked. Compare irrigated and rain-fed farms.
4. Import `Crop_Yield_Data.csv` into Tableau. Create a filled map of states coloured by average `Yield_t_ha` using a diverging palette centred on the overall average. Add a bar chart of yield by `Crop` and filters for `Season` and `Crop`. Combine them into a dashboard and identify the best-performing states.
