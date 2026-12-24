import pandas as pd

# Load Netflix dataset
df = pd.read_csv("Dataset.csv")

print("Original Dataset Shape:", df.shape)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:", df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Clean text columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()

# Save cleaned dataset
df.to_csv("cleaned_netflix.csv", index=False)

print("\nData Cleaning Completed!")
print("Cleaned Dataset Shape:", df.shape)
print("Cleaned dataset saved successfully.")