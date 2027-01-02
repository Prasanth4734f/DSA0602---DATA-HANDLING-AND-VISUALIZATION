# Set 25: Logistics Shipment Tracking — Questions

**Dataset:** `Logistics_Shipments.csv`

1. Using Python, build a Sankey diagram with `plotly.graph_objects.Sankey` showing shipment weight flowing from `Origin_Hub` to `Mode` to `Destination`. Identify the busiest corridor.
2. Using Python, plot `Distance_km` against `Transit_Days` with `seaborn.scatterplot(hue='Mode', style='On_Time')`. Interpret the speed of each mode.
3. Using Python, use `pandas.crosstab(normalize='index')` to draw a 100% stacked bar chart of `On_Time` status by `Mode` and label the on-time percentage. Recommend the most reliable mode.
4. Import `Logistics_Shipments.csv` into Tableau. Create a symbol map of destinations with size showing total `Weight_kg`, a bar chart of average `Transit_Days` by `Mode`, and an `Origin_Hub` filter. Build a dashboard and explain delivery performance.
