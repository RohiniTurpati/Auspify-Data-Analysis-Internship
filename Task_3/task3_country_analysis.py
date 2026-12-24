import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("cleaned_netflix.csv")

# Remove rows with missing country values
df = df.dropna(subset=["country"])

# Split multiple countries and count titles
country_data = df.assign(
    country=df["country"].str.split(",")
).explode("country")

country_data["country"] = country_data["country"].str.strip()

# Count titles by country
country_counts = country_data["country"].value_counts()

print("Netflix Country-Wise Content Analysis")
print("-------------------------------------")
print("Top 10 Countries:")
print(country_counts.head(10))

# Create chart
plt.figure(figsize=(10, 6))
country_counts.head(10).sort_values().plot(kind="barh")

plt.title("Top 10 Countries by Netflix Content")
plt.xlabel("Number of Titles")
plt.ylabel("Country")
plt.tight_layout()

plt.savefig("country_wise_analysis.png")
plt.show()

print("\nCountry-wise analysis completed!")
print("Chart saved successfully!")