
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
df = pd.read_csv(
    BASE_DIR / "data/processed/cleaned_sales.csv"
)

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Business KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()

profit_margin = (total_profit / total_sales) * 100
average_order_value = total_sales / total_orders

print("\n========== BUSINESS KPIs ==========")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Profit Margin:", round(profit_margin, 2), "%")
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Quantity Sold:", total_quantity)
print("Average Order Value:", round(average_order_value, 2))

# Category analysis
print("\n========== CATEGORY ANALYSIS ==========")

category = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Quantity_Sold=("Quantity", "sum")
)

print(category)

# Region analysis
print("\n========== REGION ANALYSIS ==========")

region = df.groupby("Region").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print(region)

# Customer segment analysis
print("\n========== CUSTOMER SEGMENT ANALYSIS ==========")

segment = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Total_Orders=("Order ID", "nunique")
)

print(segment)

# Save business analysis
output = BASE_DIR / "data/processed"

category.to_csv(output / "category_analysis.csv")
region.to_csv(output / "region_analysis.csv")
segment.to_csv(output / "segment_analysis.csv")

print("\nBUSINESS ANALYSIS COMPLETED!")
