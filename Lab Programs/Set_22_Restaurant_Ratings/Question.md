# Set 22: Restaurant Ratings Analysis — Questions

**Dataset:** `Restaurant_Ratings.csv`

1. Using Python, plot histograms of `Votes` before and after a `numpy.log()` transformation. Calculate skewness for both with `scipy.stats.skew()` and comment on the change.
2. Using Python, draw a bean-plot style chart of `Rating` by `Online_Order` by combining `seaborn.violinplot(inner='stick')` with short lines for each observation. Explain what the bean shape and the lines show.
3. Using Python, plot `Avg_Cost_for_Two` against `Rating` with jitter and alpha transparency, faceted by `Table_Booking` with `seaborn.relplot(col='Table_Booking')`. Discuss whether expensive restaurants are rated higher.
4. Import `Restaurant_Ratings.csv` into Tableau. Create a bar chart of average `Rating` by `Cuisine`, a scatter plot of `Avg_Cost_for_Two` against `Votes`, and filters for `Online_Order` and `Locality`. Build a dashboard and recommend a restaurant for a budget diner.
