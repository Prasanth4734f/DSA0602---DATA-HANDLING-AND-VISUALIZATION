# Set 9: Smart Home IoT Sensor Monitoring — Questions

**Dataset:** `Smart_Home_Sensors.csv`

1. Using Python, convert `Timestamp` with `pandas.to_datetime()` and plot `CO2_ppm` over time. Apply a 3-point moving average with `rolling(window=3).mean()` and overlay the smoothed line on the raw readings.
2. Using Python, draw a bar chart of mean `Temperature_C` for occupied and unoccupied readings with error bars showing ± one standard deviation (`plt.bar` with `yerr`). Interpret the effect of occupancy.
3. Using Python, create a scatter plot of `Light_Lux` against `CO2_ppm` coloured by `Occupancy` with seaborn's `'colorblind'` palette. Justify the choice of palette for readers with colour-vision deficiency.
4. Import `Smart_Home_Sensors.csv` into Tableau. Create a highlight table of average `Temperature_C` by `Room` and hour, a line chart of `Humidity_pct`, and filters for `Room` and `Occupancy`. Combine them into a dashboard and suggest energy-saving actions.
