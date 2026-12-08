
import pandas as pd
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(
    BASE_DIR / "data/processed/cleaned_sales.csv"
)

df["Order Date"] = pd.to_datetime(df["Order Date"])

# Prepare analysis sheets
category = df.groupby("Category").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).reset_index()

region = df.groupby("Region").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).reset_index()

segment = df.groupby("Segment").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum")
).reset_index()

monthly = df.groupby(
    df["Order Date"].dt.to_period("M")
)["Sales"].sum().reset_index()

monthly["Order Date"] = monthly["Order Date"].astype(str)

top_products = df.groupby("Product Name")["Sales"].sum(
).nlargest(10).reset_index()

# Create Excel workbook
excel_path = BASE_DIR / "excel" / "sales_analysis.xlsx"

with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:

    df.to_excel(writer, sheet_name="Cleaned Data", index=False)

    category.to_excel(writer, sheet_name="Category Analysis", index=False)

    region.to_excel(writer, sheet_name="Region Analysis", index=False)

    segment.to_excel(writer, sheet_name="Segment Analysis", index=False)

    monthly.to_excel(writer, sheet_name="Monthly Sales", index=False)

    top_products.to_excel(writer, sheet_name="Top Products", index=False)

    # KPI Summary
    kpi = pd.DataFrame({
        "Metric": [
            "Total Sales",
            "Total Profit",
            "Profit Margin",
            "Total Orders",
            "Total Customers",
            "Total Quantity",
            "Average Order Value"
        ],
        "Value": [
            None, None, None, None, None, None, None
        ]
    })

    kpi.to_excel(writer, sheet_name="KPI Summary", index=False)

# Add Excel formulas and formatting
wb = load_workbook(excel_path)

ws = wb["KPI Summary"]
data_ws = wb["Cleaned Data"]

sales_col = get_column_letter(
    list(df.columns).index("Sales") + 1
)

profit_col = get_column_letter(
    list(df.columns).index("Profit") + 1
)

quantity_col = get_column_letter(
    list(df.columns).index("Quantity") + 1
)

order_col = get_column_letter(
    list(df.columns).index("Order ID") + 1
)

customer_col = get_column_letter(
    list(df.columns).index("Customer ID") + 1
)

last_row = len(df) + 1

ws["B2"] = f"=SUM('Cleaned Data'!{sales_col}2:{sales_col}{last_row})"
ws["B3"] = f"=SUM('Cleaned Data'!{profit_col}2:{profit_col}{last_row})"
ws["B4"] = "=B3/B2"
ws["B4"].number_format = "0.00%"
ws["B5"] = f"=COUNTA('Cleaned Data'!{order_col}2:{order_col}{last_row})"
ws["B6"] = f"=COUNTA('Cleaned Data'!{customer_col}2:{customer_col}{last_row})"
ws["B7"] = f"=SUM('Cleaned Data'!{quantity_col}2:{quantity_col}{last_row})"
ws["B8"] = "=B2/B5"

# Format all sheets
for sheet in wb.worksheets:
    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            "solid", fgColor="1F4E78"
        )
        cell.alignment = Alignment(horizontal="center")

    for column in sheet.columns:
        letter = get_column_letter(column[0].column)
        max_length = max(
            len(str(cell.value or ""))
            for cell in column[:1000]
        )
        sheet.column_dimensions[letter].width = min(
            max_length + 3, 35
        )

wb.calculation.fullCalcOnLoad = True
wb.calculation.forceFullCalc = True
wb.save(excel_path)

print("Excel report created successfully!")
print("Location:", excel_path)
