
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("cleaned_netflix.csv")

# Count Movies and TV Shows
content_counts = df["type"].value_counts()

print("Netflix Content Type Analysis")
print("-----------------------------")
print(content_counts)

# Calculate percentages
percentages = (content_counts / len(df)) * 100

print("\nContent Type Percentages:")
print(percentages.round(2))

# Create bar chart
plt.figure(figsize=(8, 5))
content_counts.plot(kind="bar", color=["skyblue", "orange"])

plt.title("Netflix Movies vs TV Shows")
plt.xlabel("Content Type")
plt.ylabel("Number of Titles")
plt.xticks(rotation=0)
plt.tight_layout()

# Save chart
plt.savefig("content_type_analysis.png")
plt.show()

print("\nDashboard chart saved successfully!")
