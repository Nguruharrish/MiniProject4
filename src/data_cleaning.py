import pandas as pd

# Load raw data
df = pd.read_csv("data/raw/restaurants.csv")

# Remove duplicates
df = df.drop_duplicates()

# Replace '--' with NaN
df.replace("--", pd.NA, inplace=True)

# Convert numeric columns properly
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
df["rating_count"] = pd.to_numeric(df["rating_count"], errors="coerce")
df["cost"] = pd.to_numeric(df["cost"], errors="coerce")

# Fill missing numeric values with median
df["rating"].fillna(df["rating"].median(), inplace=True)
df["rating_count"].fillna(df["rating_count"].median(), inplace=True)
df["cost"].fillna(df["cost"].median(), inplace=True)

# Fill missing categorical values with mode
df["city"].fillna(df["city"].mode()[0], inplace=True)
df["cuisine"].fillna(df["cuisine"].mode()[0], inplace=True)

# Keep only required columns
df = df[["name", "city", "cuisine", "rating", "rating_count", "cost"]]

# Reset index
df = df.reset_index(drop=True)

# Save cleaned data
df.to_csv("data/cleaned/cleaned_data.csv", index=False)

print("Cleaned data saved successfully.")
print("Number of rows:", len(df))
