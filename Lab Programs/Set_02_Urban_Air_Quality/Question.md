# Set 2: Urban Air Quality Monitoring — Questions

**Dataset:** `Air_Quality_Index.csv`

1. Using Python, reshape the pollutant columns into long format with `pandas.melt()` and draw a grouped bar chart of `PM2_5`, `PM10` and `NO2` for every station with `seaborn.barplot()`. Add a dashed reference line at `60 µg/m³` with `axhline()` and identify the stations that exceed it.
2. Using Python, create a heatmap of pollutant levels (`Station × Pollutant`) with `seaborn.heatmap()` and the `'viridis'` colormap. Explain why a sequential colormap is more suitable than a rainbow (`'jet'`) colormap for this data.
3. Using Python, convert `AQI_Category` into an ordered pandas Categorical (`Good < Satisfactory < Poor < Very Poor < Severe`). Draw a bar chart of the number of readings in each category with the sequential `'Reds'` palette so that colours darken with severity. Relate severity to the month of measurement.
4. Import `Air_Quality_Index.csv` into Tableau. Create a symbol map of the cities with circle size showing average `PM2_5` and colour showing `AQI_Category`. Add a bar chart comparing `PM2_5` and `PM10` by city and a filter for `Month`. Combine both into a dashboard and describe the seasonal pattern.
