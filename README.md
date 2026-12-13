# Analyze Daily Weather Data

Cleans a small daily weather dataset (temperature, precipitation, humidity), computes summaries, plots trends and distributions, and tries rainfall prediction with linear regression.

Dataset: `weather.csv`, provided with the Slash Mark starter material. It has no date column, so rows are treated as consecutive days.

## Run
    pip install -r requirements.txt
    python weather_analysis.py

## Findings
- Average temperature was 13.9 °C, ranging from 2.05 to 28.3 °C.
- It rained on 103 of 366 days; the most in one day was 39.8 mm.
- Humidity fell as temperature rose (correlation -0.36) and rose slightly with rainfall (0.26).
- Temperature and humidity alone predict rainfall poorly (R2 = 0.05).
