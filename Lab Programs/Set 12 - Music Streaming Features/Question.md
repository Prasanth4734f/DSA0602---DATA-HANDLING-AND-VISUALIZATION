# Set 12: Music Streaming Audio Features — Questions

**Dataset:** `Music_Streaming_Tracks.csv`

1. Using Python, scale `Tempo_BPM`, `Energy`, `Danceability`, `Valence` and `Duration_sec` with `StandardScaler` and perform PCA with `scikit-learn`. Draw a PCA biplot (scores plus loading arrows) and explain which features drive the first two components.
2. Using Python, draw a radar chart on Matplotlib polar axes comparing the `Energy`, `Danceability` and `Valence` profiles of Pop, Rock and Classical tracks.
3. Using Python, create a horizontal lollipop chart of `Streams_Mn` sorted in descending order, coloured by `Genre` with the seaborn `'Set2'` palette. State which audio features the top tracks share.
4. Import `Music_Streaming_Tracks.csv` into Tableau. Create a scatter plot of `Energy` against `Danceability` with size showing `Streams_Mn` and colour showing `Genre`, and a bar chart of streams by `Genre`. Add a `Genre` filter and build a dashboard.
