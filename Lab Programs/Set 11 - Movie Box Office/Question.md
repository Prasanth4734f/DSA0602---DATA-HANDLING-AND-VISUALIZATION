# Set 11: Movie Box Office and OTT Performance — Questions

**Dataset:** `Movie_Performance.csv`

1. Using Python, calculate return on investment (`(Box_Office_Cr − Budget_Cr) / Budget_Cr`) and draw a diverging horizontal bar chart of ROI relative to the average ROI, with above-average and below-average bars in different colours.
2. Using Python, plot `Budget_Cr` against `Box_Office_Cr` on log–log axes and add a `y = x` break-even reference line. Explain what it means for a movie to fall above or below the line.
3. Using Python, create a treemap of `Box_Office_Cr` grouped by `Language` and `Genre` with `plotly.express.treemap()`. Identify the language that dominates collections.
4. Import `Movie_Performance.csv` into Tableau. Create a bar chart of total `Box_Office_Cr` by `OTT_Platform` and a scatter plot of `IMDb_Rating` against ROI (calculated field). Add filters for `Language` and `Genre`. Build a dashboard and discuss whether high ratings mean high earnings.
