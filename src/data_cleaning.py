
import pandas as pd
import numpy as np
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset location
input_file = BASE_DIR / "data" / "raw" / "SampleSuperstore.csv"

# Output location
output_file = BASE_DIR / "data" / "processed" / "cleaned_sales.csv"

# Load dataset
df = pd.read_csv(input_file, encoding="latin1")

print("FIRST FIVE RECORDS:")
print(df.head())

print("\nDATASET INFORMATION:")
df.info()

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], errors="coerce"
)

# Save cleaned data
df.to_csv(output_file, index=False)

print("\nDATA CLEANING COMPLETED!")
print("Final Dataset Shape:", df.shape)
print("Saved file:", output_file)
