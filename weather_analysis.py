"""Task 1: Analyze Daily Weather Data (cleaning, EDA, trends, distributions)."""
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

# 1. Load the data (one row per day; the file has no date column)
raw = pd.read_csv("weather.csv")
raw.index = pd.RangeIndex(1, len(raw) + 1, name="day")
print(raw.head())
raw.info()

# 2. Clean the data
print("\nMissing values:\n", raw.isna().sum()[raw.isna().sum() > 0])
print("Duplicate rows:", raw.duplicated().sum())
df = pd.DataFrame({
    "temperature": (raw["MinTemp"] + raw["MaxTemp"]) / 2,
    "precipitation": raw["Rainfall"],
    "humidity": (raw["Humidity9am"] + raw["Humidity3pm"]) / 2,
})
df[["temperature", "humidity"]] = df[["temperature", "humidity"]].interpolate(
    limit_direction="both"
)
df["precipitation"] = df["precipitation"].fillna(0)

# 3. Summaries
print("\nSummary statistics:\n", df.describe().round(2))
print("\nHottest day:", df["temperature"].idxmax())
print("Coldest day:", df["temperature"].idxmin())
print("Wettest day:", df["precipitation"].idxmax())
print("Rainy days:", int((df["precipitation"] > 0).sum()))
print("\nCorrelation:\n", df.corr().round(2))

units = {"temperature": "°C", "precipitation": "mm", "humidity": "%"}

# 4. Trends over time
fig, axes = plt.subplots(3, 1, figsize=(12, 9), sharex=True)
for ax, (col, unit) in zip(axes, units.items()):
    ax.plot(df.index, df[col], alpha=0.4, label="daily")
    ax.plot(df.index, df[col].rolling(7).mean(), label="7-day average")
    ax.set_ylabel(f"{col} ({unit})")
    ax.legend()
axes[0].set_title("Daily weather trends")
axes[-1].set_xlabel("day")
fig.tight_layout()
fig.savefig("time_series.png", dpi=150)

# 5. Distributions
fig, axes = plt.subplots(1, 3, figsize=(14, 4))
for ax, (col, unit) in zip(axes, units.items()):
    ax.hist(df[col], bins=30, edgecolor="black")
    ax.set_title(f"{col} distribution")
    ax.set_xlabel(unit)
    ax.set_ylabel("days")
fig.tight_layout()
fig.savefig("distributions.png", dpi=150)

# 6. Relationships between variables
pd.plotting.scatter_matrix(df, figsize=(9, 9))
plt.savefig("relationships.png", dpi=150)

# 7. Predict rainfall with linear regression
X_train, X_test, y_train, y_test = train_test_split(
    df[["temperature", "humidity"]], df["precipitation"],
    test_size=0.2, random_state=42,
)
model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)
print("\nRainfall prediction")
print("Mean squared error:", round(mean_squared_error(y_test, pred), 2))
print("R2 score:", round(r2_score(y_test, pred), 2))

print("\nDone. Charts saved.")
