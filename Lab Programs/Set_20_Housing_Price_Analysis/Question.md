# Set 20: Residential Housing Price Analysis — Questions

**Dataset:** `Housing_Prices.csv`

1. Using Python, calculate price per square foot and draw a raincloud-style plot by `Locality_Type` by combining a half violin, a boxplot and a stripplot in seaborn. Compare urban and suburban properties.
2. Using Python, plot `Area_sqft` against `Price_Lakh` with a regression line and confidence band using `seaborn.lmplot(col='Locality_Type')`. Interpret the slope in each panel.
3. Using Python, plot `Distance_Metro_km` against price per square foot with a LOWESS curve (`seaborn.regplot(lowess=True)`) and highlight properties within 1.5 km of a metro station. Explain the effect of metro access.
4. Import `Housing_Prices.csv` into Tableau. Create a symbol map of average `Price_Lakh` by `City`, a bar chart of price by `Bedrooms`, and a slider filter for `Area_sqft`. Build a dashboard and suggest the best-value city.
