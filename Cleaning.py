import pandas as pd

# Load dataset
df = pd.read_csv("Mall_Customers.csv")

# Show first 5 rows
print(df.head())
import pandas as pd

# Load dataset
df = pd.read_csv("Mall_Customers.csv")

# Show first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Show dataset information
print("\nDATASET INFO:")
print(df.info())
import pandas as pd

# Load dataset
df = pd.read_csv("Mall_Customers.csv")

# Show first 5 rows
print("FIRST 5 ROWS:")
print(df.head())

# Dataset information
print("\nDATASET INFO:")
print(df.info())

# Check missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Fill missing values
df["Gender"] = df["Gender"].fillna("Unknown")

# Remove duplicate rows
df = df.drop_duplicates()

# Standardize Gender column
df["Gender"] = df["Gender"].str.lower()

# Clean column names
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")

# Final cleaned dataset info
print("\nCLEANED DATASET INFO:")
print(df.info())

# Save cleaned dataset
df.to_csv("cleaned_mall_customers.csv", index=False)

print("\nData cleaning completed successfully!")