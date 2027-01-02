# Set 27: Call Center Service Quality — Questions

**Dataset:** `Call_Center_Log.csv`

1. Using Python, draw overlapping semi-transparent KDE plots of `Handle_Time_min` for each `Channel` with `seaborn.kdeplot(hue='Channel', fill=True, alpha=0.4)`. Compare the channels.
2. Using Python, treat `CSAT` (1–5) as a Likert scale and draw a diverging stacked horizontal bar chart for each `Agent`, centred on the neutral score (3), using Matplotlib `barh` with left offsets.
3. Using Python, plot `Wait_Time_sec` against `CSAT` with jittered points and calculate the Spearman correlation with `scipy.stats.spearmanr()`. Explain how waiting affects satisfaction.
4. Import `Call_Center_Log.csv` into Tableau. Create a line chart of calls by `Hour`, a bar chart of resolution rate by `Agent`, and a `Channel` filter. Build a service-quality dashboard and identify the agent who needs coaching.
