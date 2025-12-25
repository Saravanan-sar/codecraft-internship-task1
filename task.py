
import pandas as pd
import matplotlib.pyplot as plt

# Load World Bank CSV
df = pd.read_csv(
    "API_SP.POP.TOTL_DS2_en_csv_v2_34.csv",
    skiprows=4
)

# Select starting year
year = "1961"

# Extract country & population
data = df[["Country Name", year]].dropna()

# Convert to numeric
data[year] = pd.to_numeric(data[year], errors="coerce")

# Top 10 countries in 1961
top10 = data.sort_values(by=year, ascending=False).head(10)

# Bar chart
plt.figure(figsize=(12,6))
plt.bar(top10["Country Name"], top10[year])
plt.xlabel("Country")
plt.ylabel("Population")
plt.title("Top 10 Most Populated Countries (1961)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
