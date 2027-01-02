# Set 23: Library Book Circulation — Questions

**Dataset:** `Library_Circulation.csv`

1. Using Python, draw a grouped bar chart and a stacked bar chart of `Issues_Per_Month` by `Subject` and `Format` in side-by-side subplots. State which layout makes the format comparison easier and why.
2. Using Python, create a dumbbell chart in Matplotlib (`plt.hlines` between two scatter points) comparing `Print` and `eBook` issues for `AI` and `Data Science`. Interpret the shift towards digital reading.
3. Using Python, plot monthly `Issues_Per_Month` as a line chart for each `Format` with markers, and annotate the month with the highest circulation using `ax.annotate()`.
4. Import `Library_Circulation.csv` into Tableau. Create a heatmap of `Overdue_Count` (`Subject × Month`), a pie chart of the `Format` share, and a `Subject` filter. Build a dashboard and suggest how the library could reduce overdue books.
