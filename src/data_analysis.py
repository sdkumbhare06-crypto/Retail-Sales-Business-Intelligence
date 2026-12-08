
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
df = pd.read_csv(BASE_DIR / "data/processed/cleaned_sales.csv")

# Create chart folder
CHART_DIR = BASE_DIR / "reports/charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)

# Basic statistics
print("DATASET SHAPE:", df.shape)

print("\nSALES SUMMARY:")
print(df["Sales"].describe())

print("\nPROFIT SUMMARY:")
print(df["Profit"].describe())

print("\nTOTAL SALES:", df["Sales"].sum())
print("TOTAL PROFIT:", df["Profit"].sum())

# 1. Sales by Category
category_sales = df.groupby("Category")["Sales"].sum()

category_sales.plot(kind="bar", title="Sales by Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(CHART_DIR / "sales_by_category.png")
plt.show()

# 2. Profit by Region
region_profit = df.groupby("Region")["Profit"].sum()

region_profit.plot(kind="bar", title="Profit by Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(CHART_DIR / "profit_by_region.png")
plt.show()

# 3. Monthly Sales Trend
df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
)

monthly_sales.index = monthly_sales.index.astype(str)

monthly_sales.plot(
    kind="line",
    marker="o",
    title="Monthly Sales Trend"
)

plt.xticks(rotation=45)
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(CHART_DIR / "monthly_sales.png")
plt.show()

# 4. Top 10 Products
top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .nlargest(10)
)

top_products.sort_values().plot(
    kind="barh",
    title="Top 10 Products by Sales"
)

plt.xlabel("Sales")
plt.tight_layout()
plt.savefig(CHART_DIR / "top_products.png")
plt.show()

print("\nEDA COMPLETED SUCCESSFULLY!")
