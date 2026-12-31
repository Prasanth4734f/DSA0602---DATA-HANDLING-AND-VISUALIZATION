# Set 7: Wearable Fitness Tracker Analysis — Questions

**Dataset:** `Fitness_Tracker_Data.csv`

1. Using Python, compute the correlation matrix of all numeric variables and draw a clustered correlogram with `seaborn.clustermap()` using the diverging `'coolwarm'` colormap. Identify the strongest positive and negative relationships.
2. Using Python, create a scatter plot of `Daily_Steps` against `Sleep_Hours` with `alpha=0.6` and overlay density contour lines with `seaborn.kdeplot()`. Interpret the pattern.
3. Using Python, standardise the numeric variables with `scipy.stats.zscore()` and draw a heatmap (`User × Variable`) with the `'RdBu_r'` colormap centred at zero (`center=0`). Describe the profile of each user.
4. Import `Fitness_Tracker_Data.csv` into Tableau. Create a bar chart of average `Daily_Steps` by `Gender` and a scatter plot of `Active_Minutes` against `Calories_Burned` with a trend line. Add age bins as a filter. Combine them into a dashboard and interpret activity levels.
