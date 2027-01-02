# Set 24: Metro Rail Ridership — Questions

**Dataset:** `Metro_Ridership.csv`

1. Using Python, plot `Entries` and `Exits` by `Hour` as line charts for each `Station` with `seaborn.relplot(kind='line', col='Station')`. Identify the morning and evening peaks.
2. Using Python, pivot the data and create a heatmap of `Entries` for `Station × Hour` with `seaborn.heatmap(annot=True, cmap='cividis')`. Explain why a perceptually uniform colormap is used.
3. Using Python, calculate net flow (`Entries − Exits`) for each record and draw a diverging horizontal bar chart with different colours for positive and negative values. Explain which stations act as origins and which as destinations.
4. Import `Metro_Ridership.csv` into Tableau. Create a highlight table of `Entries` by `Station` and `Hour`, a bar chart of `Avg_Wait_min` by `Line`, and a `Day_Type` filter. Build a dashboard and suggest how to adjust train frequency.
