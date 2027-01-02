# Set 26: Manufacturing Quality Control — Questions

**Dataset:** `Production_Quality.csv`

1. Using Python, calculate the defect rate (%) for each batch and draw a control-chart style line plot with the mean and ± 3 standard-deviation limits drawn with `ax.axhline()`. Identify any batch outside the limits.
2. Using Python, build a Pareto chart of total `Defects` by `Machine`: sorted bars with a cumulative-percentage line on a secondary axis. State which machine causes most defects.
3. Using Python, plot `Vibration_mm_s` against defect rate with `seaborn.regplot()` and colour the points by `Shift`. Interpret the relationship.
4. Import `Production_Quality.csv` into Tableau. Create a heatmap of defect rate (`Machine × Shift`), a KPI for overall defect rate, and a `Machine` filter. Build a quality dashboard and recommend corrective actions.
