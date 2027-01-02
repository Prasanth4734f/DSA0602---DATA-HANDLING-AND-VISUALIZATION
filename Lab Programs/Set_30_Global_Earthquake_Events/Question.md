# Set 30: Global Earthquake Events — Questions

**Dataset:** `Earthquake_Events.csv`

1. Using Python, plot the events on a world map in the Robinson projection with Cartopy (`ccrs.Robinson()`), with marker size showing `Magnitude` and colour showing `Depth_km`. Compare it with the `PlateCarree` projection.
2. Using Python, plot `Magnitude` against `Depth_km` with the depth axis inverted (`ax.invert_yaxis()`) so that deeper events appear lower. Interpret the pattern.
3. Using Python, calculate the energy released by each event (`10^(1.5 × Magnitude + 4.8)` joules) and plot it on a log scale. Explain why a 1-point rise in magnitude is a large increase in energy.
4. Import `Earthquake_Events.csv` into Tableau. Create a map of events with size showing `Magnitude`, use Pages to animate events by `Event_Date`, and add a `Region` filter. Build a dashboard and describe the global distribution.
