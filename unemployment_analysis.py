import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("Unemployment in India.csv")

print("First 5 Rows:")
print(df.head())

# -----------------------------
# Data Cleaning
# -----------------------------
df.columns = df.columns.str.strip()

df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

df.dropna(inplace=True)

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# -----------------------------
# Basic Statistics
# -----------------------------
print("\nStatistics")
print(df.describe())

# -----------------------------
# Average Unemployment by Region
# -----------------------------
region_avg = df.groupby("Region")["Estimated Unemployment Rate (%)"].mean().sort_values()

plt.figure(figsize=(12,6))
region_avg.plot(kind="bar", color="skyblue")
plt.title("Average Unemployment Rate by Region")
plt.xlabel("Region")
plt.ylabel("Unemployment Rate (%)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# -----------------------------
# Monthly Trend
# -----------------------------
df["Month"] = df["Date"].dt.month_name()

monthly_avg = df.groupby("Month")["Estimated Unemployment Rate (%)"].mean()

months = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

monthly_avg = monthly_avg.reindex(months)

plt.figure(figsize=(10,5))
monthly_avg.plot(marker="o")
plt.title("Monthly Average Unemployment Rate")
plt.xlabel("Month")
plt.ylabel("Unemployment Rate (%)")
plt.grid(True)
plt.show()

# -----------------------------
# Covid-19 Impact
# -----------------------------
covid = df[df["Date"] >= "2020-03-01"]
before = df[df["Date"] < "2020-03-01"]

print("\nAverage Before Covid:",
      before["Estimated Unemployment Rate (%)"].mean())

print("Average During Covid:",
      covid["Estimated Unemployment Rate (%)"].mean())

plt.figure(figsize=(12,6))
sns.lineplot(
    data=df,
    x="Date",
    y="Estimated Unemployment Rate (%)"
)
plt.axvline(pd.Timestamp("2020-03-01"),
            color="red",
            linestyle="--",
            label="Covid Start")
plt.title("Unemployment Rate Over Time")
plt.legend()
plt.show()

# -----------------------------
# Area Comparison
# -----------------------------
plt.figure(figsize=(6,5))
sns.boxplot(
    x="Area",
    y="Estimated Unemployment Rate (%)",
    data=df
)
plt.title("Urban vs Rural Unemployment")
plt.show()

# -----------------------------
# Heatmap
# -----------------------------
pivot = df.pivot_table(
    values="Estimated Unemployment Rate (%)",
    index="Region",
    columns="Area",
    aggfunc="mean"
)

plt.figure(figsize=(8,10))
sns.heatmap(pivot, annot=True, cmap="YlOrRd")
plt.title("Average Unemployment Rate")
plt.show()

# -----------------------------
# Insights
# -----------------------------
print("\n------------ INSIGHTS ------------")
print("1. Covid-19 increased unemployment rates significantly.")
print("2. Some regions have consistently higher unemployment.")
print("3. Monthly trends indicate seasonal changes.")
print("4. Urban and Rural unemployment rates differ.")
print("5. These insights can help governments design employment policies.")