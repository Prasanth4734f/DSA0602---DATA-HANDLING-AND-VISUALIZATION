# Set 7: Wearable Fitness Tracker Analysis — Commands & Results

## 1. Run the Python Program
```cmd
cd "c:\Subjects\DSA0602 - Data Handling and Data Visualization\Lab Programs\Set 07 - Wearable Fitness Tracker"
python set7_programs.py
```

## 2. Open Generated Graphs
```cmd
start q1_clustered_correlogram.png
start q2_steps_sleep_kde.png
start q3_zscore_heatmap.png
```

## 3. Expected Terminal Output
```text
=== Q1: Correlation Matrix ===
                  Age  Daily_Steps  ...  Sleep_Hours  Resting_HR
Age              1.00         0.33  ...         0.30       -0.31
Daily_Steps      0.33         1.00  ...         0.99       -0.99
Active_Minutes   0.39         1.00  ...         0.99       -0.99
Calories_Burned  0.27         0.20  ...         0.14       -0.16
Sleep_Hours      0.30         0.99  ...         1.00       -1.00
Resting_HR      -0.31        -0.99  ...        -1.00        1.00
```
