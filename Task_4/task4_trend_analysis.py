import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("cleaned_netflix.csv")

# Count content by release year
year_counts = df["release_year"].value_counts().sort_index()

print("Netflix Release Year Trend Analysis")
print("----------------------------------")
print(year_counts.tail(20))

# Create chart
plt.figure(figsize=(12, 6))
year_counts.plot(kind="line", marker="o")

plt.title("Netflix Content Release Year Trends")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.grid(True)
plt.tight_layout()

plt.savefig("release_year_trend.png")
plt.show()

print("\nTrend analysis completed!")
print("Chart saved successfully!")