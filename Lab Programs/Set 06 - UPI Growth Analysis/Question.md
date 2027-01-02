# Set 6: Digital Payment (UPI) Growth Analysis — Questions

**Dataset:** `UPI_Transactions_Quarterly.csv`

1. Using Python, create a quarterly pandas time series of `Txn_Volume_Mn` and decompose it with `statsmodels seasonal_decompose(period=4)`. Plot the trend, seasonal and residual components and describe each one.
2. Using Python, plot `Txn_Volume_Mn` on a linear axis and on a log axis side by side. Calculate quarter-on-quarter growth (%) with `pct_change()` and state whether the growth looks exponential.
3. Using Python, draw a 100% stacked area chart of `P2P_Share_pct` and `P2M_Share_pct` across the quarters with `plt.stackplot()`. Interpret the shift from person-to-person to merchant payments.
4. Import `UPI_Transactions_Quarterly.csv` into Tableau. Create a dual-axis chart with `Txn_Volume_Mn` as bars and `Txn_Value_Rs_Cr` as a line for each quarter. Use Tableau's forecasting feature to predict the next four quarters and add a `Year` filter. Build a dashboard and comment on the forecast.
