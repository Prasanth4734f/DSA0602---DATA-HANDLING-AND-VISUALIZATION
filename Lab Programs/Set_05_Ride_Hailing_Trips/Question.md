# Set 5: Ride-Hailing Trip Analysis — Questions

**Dataset:** `Ride_Hailing_Trips.csv`

1. Using Python, calculate fare per km and draw a lollipop chart (`plt.hlines` with marker points) of the average fare per km by `Vehicle_Type`, ordered from highest to lowest.
2. Using Python, plot `Distance_km` against `Fare_Rs` in two side-by-side subplots: one on linear axes and one with `ax.set_xscale('log')` and `ax.set_yscale('log')`. Explain when logarithmic axes make a relationship easier to read.
3. Using Python, draw a line chart of `Surge_Multiplier` by `Pickup_Hour`. Plot trips with a surge above 1.4 in a contrasting colour and the rest in grey, and annotate the highest surge with `ax.annotate()`. Explain how colour is used to draw attention.
4. Import `Ride_Hailing_Trips.csv` into Tableau. Create a heatmap of average `Wait_Time_min` (`Pickup_Hour × Vehicle_Type`), add KPI cards for total trips and average fare, and add a filter for `Trip_Date`. Combine them into a dashboard and identify peak-demand periods.
