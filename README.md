# Analyze Daily Weather Data

## Dataset source
`weather.csv`, provided with the Slash Mark starter code. It has 366 rows and no date column, so each row is treated as one day.

## Method
1. Checked data types and duplicate rows.
2. Temperature = average of min and max; humidity = average of 9am and 3pm.
3. Checked for missing values: none in the columns used (the code still fills any that appear).
4. Checked outliers with the 1.5 x IQR rule. Heavy-rain days were kept as plausible real events.
5. Summary statistics, time-series, distribution and correlation charts.
6. Linear regression to predict rainfall from temperature and humidity.

## Insights
- The average temperature was 13.9 °C, ranging from 2.05 to 28.3 °C.
- It rained on 103 of 366 days; the wettest day had 39.8 mm.
- Warmer days tended to be less humid (correlation -0.36).
- Rainfall tended to be slightly higher on humid days (correlation 0.26).
- Temperature and humidity alone cannot predict rainfall well (R2 = 0.05).

## Charts
![Time series](time_series.png)
![Distributions](distributions.png)
![Outliers](outliers.png)
![Correlation](correlation.png)

## Run
    pip install pandas matplotlib seaborn scikit-learn jupyter
    jupyter notebook weather_analysis.ipynb
