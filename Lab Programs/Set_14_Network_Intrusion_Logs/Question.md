# Set 14: Network Intrusion and Cybersecurity Logs — Questions

**Dataset:** `Network_Intrusion_Logs.csv`

1. Using Python, plot `Packets` against `Bytes_KB` on log10 axes with `seaborn.scatterplot(hue='Attack_Type')`. Explain why log axes are needed for traffic volumes.
2. Using Python, build a network graph with NetworkX linking each `Attack_Type` node to its `Detected_By` node, with edge width proportional to `Severity`, and draw it with a spring layout. Identify the most critical defence layer.
3. Using Python, reshape the data with `pandas.pivot_table()` and create a heatmap of `Severity` for `Attack_Type × Target_Server` with the `'Reds'` colormap and annotated values. State which server faces the most severe attacks.
4. Import `Network_Intrusion_Logs.csv` into Tableau. Create a bar chart of the number of attacks by `Attack_Type`, a treemap of `Bytes_KB` by `Target_Server`, and a filter for `Severity`. Build a security-monitoring dashboard and interpret it.
