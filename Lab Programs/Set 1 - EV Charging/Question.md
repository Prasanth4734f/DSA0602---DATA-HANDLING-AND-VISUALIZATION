# Set 1: EV Charging Station Utilization — Questions

**Dataset:** `EV_Charging_Sessions.csv`

1. Using Python, plot `Energy_kWh` against `Start_Hour` as a radial bar chart using Matplotlib polar axes (`subplot_kw={'projection': 'polar'}`). Draw the same data as a Cartesian bar chart and state which view shows the daily charging cycle more clearly.
2. Using Python, create a violin plot of `Duration_min` by `Charger_Type` with `seaborn.violinplot()` and overlay the individual sessions with `seaborn.stripplot(jitter=True)`. Compare the spread and median duration of fast and slow chargers.
3. Using Python, calculate the cost per kWh for every session with pandas. Draw a Cleveland dot plot of the average cost per kWh for each `Station_City`, sorted from highest to lowest, and explain the price differences.
4. Import `EV_Charging_Sessions.csv` into Tableau. Build a highlight table of `Energy_kWh` (`Station_City × Charger_Type`), a line chart of monthly energy delivered, and add filters for `Charger_Type` and `Session_Date`. Combine them into an interactive dashboard.
