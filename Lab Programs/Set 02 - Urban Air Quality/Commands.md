# Set 2: Urban Air Quality Monitoring — Commands & Results

## 1. Run the Python Program
```cmd
cd "c:\Subjects\DSA0602 - Data Handling and Data Visualization\Lab Programs\Set 02 - Urban Air Quality"
python set2_programs.py
```

## 2. Open Generated Graphs
```cmd
start q1_grouped_pollutants.png
start q2_pollutant_heatmap.png
start q3_aqi_severity_bar.png
```

## 3. Expected Terminal Output
```text
=== Q1: Stations exceeding 60 ug/m3 (PM2_5) ===
      City      Station  PM2_5  PM10  NO2
0    Delhi  Anand Vihar    245   410   68
2   Mumbai       Bandra     98   180   45
4  Kolkata   Ballygunge    160   260   55

=== Q3: AQI Category vs Month ===
       Station Month  AQI_Category
3       Colaba   Aug          Good
1     RK Puram   Jul  Satisfactory
5     Jadavpur   Jun  Satisfactory
2       Bandra   Dec          Poor
4   Ballygunge   Jan     Very Poor
0  Anand Vihar   Nov        Severe
```
