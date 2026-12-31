# Set 19: Weather Station Climate Profile — Questions

**Dataset:** `Weather_Station_Monthly.csv`

1. Using Python, draw the monthly temperature range as a shaded band between `Min_Temp_C` and `Max_Temp_C` with `plt.fill_between()`, and plot `Avg_Temp_C` as a line on top. Keep months in calendar order.
2. Using Python, create a polar bar chart (rainfall rose) of `Rainfall_mm` by month on Matplotlib polar axes. Compare it with an ordinary bar chart and identify the wettest season.
3. Using Python, build a climograph with `Rainfall_mm` as bars and `Avg_Temp_C` as a line on a secondary axis created with `ax.twinx()`. Discuss the risk of misleading readers with dual axes.
4. Import `Weather_Station_Monthly.csv` into Tableau. Create a highlight table of all monthly measures with a diverging colour scale, a line chart of `Avg_Temp_C` and `Humidity_pct`, and a `Month` filter. Build a dashboard and describe the climate of the station.
