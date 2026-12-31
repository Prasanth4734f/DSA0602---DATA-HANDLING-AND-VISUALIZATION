# Set 4: Food Delivery Performance — Questions

**Dataset:** `Food_Delivery_Orders.csv`

1. Using Python, plot three histograms of `Delivery_Time_min` with bin widths of 5, 10 and 15 minutes in a `1 × 3` Matplotlib subplot grid. Explain how the bin width changes the visible shape of the distribution.
2. Using Python, create a bubble chart of `Distance_km` against `Delivery_Time_min` with Matplotlib scatter, using marker size for `Order_Value_Rs` and a continuous colormap with a colour bar for `Rating`. Add a regression line with `numpy.polyfit()` and interpret the result.
3. Using Python, compute travel time (`Delivery_Time_min − Prep_Time_min`) and show preparation and travel time as a stacked bar chart with `DataFrame.plot(kind='bar', stacked=True)`. Identify the orders that lose most time on the road.
4. Import `Food_Delivery_Orders.csv` into Tableau. Create a bar chart of average `Delivery_Time_min` by `City` and a scatter plot of `Delivery_Time_min` against `Rating`. Add a parameter to show the top N cuisines and a filter for `City`. Build an interactive dashboard and summarise the findings.
