# Set 21: Startup Funding Landscape — Questions

**Dataset:** `Startup_Funding.csv`

1. Using Python, plot `Amount_USD_Mn` as a bar chart on a log10 axis and as a dot plot on the same axis in two subplots. Explain why bars on a log scale break the principle of proportional ink.
2. Using Python, create a bubble chart of `Employees` against `Valuation_USD_Mn` (log y-axis), with bubble size showing `Amount_USD_Mn` and colour showing `Sector`. Identify the most efficient startup.
3. Using Python, build an interactive sunburst chart with `plotly.express.sunburst(path=['Funding_Round', 'Sector'], values='Amount_USD_Mn')`. Describe how funding is distributed across stages.
4. Import `Startup_Funding.csv` into Tableau. Create a symbol map of total funding by `City`, a bar chart by `Funding_Round`, and filters for `Sector` and `Founded_Year`. Build a dashboard and identify the leading startup hub.
