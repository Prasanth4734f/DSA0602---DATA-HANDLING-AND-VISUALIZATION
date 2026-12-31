# Set 16: Flight Delay Analysis — Questions

**Dataset:** `Flight_Delay_Records.csv`

1. Using Python, plot `Dep_Delay_min` against `Arr_Delay_min` and add a `y = x` reference line with `ax.axline()`. Explain what points above and below the line mean.
2. Using Python, draw the ECDF of `Arr_Delay_min` with `seaborn.ecdfplot()` and add a vertical line at 15 minutes. Read off the percentage of flights that arrived on time.
3. Using Python, compute the mean and standard error of `Arr_Delay_min` by `Airline` with `groupby()` and draw a dot plot with error bars using `plt.errorbar()`. Comment on which airline is most reliable.
4. Import `Flight_Delay_Records.csv` into Tableau. Add latitude and longitude for each airport and create an origin–destination route map coloured by average delay. Add a bar chart of `Delay_Cause` and an `Airline` filter. Build a dashboard and explain the main delay causes.
