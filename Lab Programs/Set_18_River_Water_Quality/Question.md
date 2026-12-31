# Set 18: River Water Quality Assessment — Questions

**Dataset:** `River_Water_Quality.csv`

1. Using Python, draw a bar chart of `Coliform_MPN` for each river on a linear axis and again with `ax.set_yscale('log')`. Explain why the linear version hides most of the rivers.
2. Using Python, create an interactive Folium map of the sites with `CircleMarkers` coloured by DO category (`Good ≥ 6`, `Moderate 4–6`, `Poor < 4`) and popups showing all readings. Save it as an HTML file.
3. Using Python, plot `BOD_mg_L` against `DO_mg_L`, label each river, and shade the region where BOD exceeds 3 mg/L with `ax.axhspan()`. Identify the most polluted site.
4. Import `River_Water_Quality.csv` into Tableau. Create a map of the sites with colour showing `pH` and size showing `BOD_mg_L`. Add a parameter that lets users switch the mapped metric, and a `Season` filter. Build a dashboard and summarise river health.
