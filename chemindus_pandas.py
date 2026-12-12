import pandas as pd
import numpy as np

np.random.seed(42)

total_records = 10000

chemical_names = [
    "Sulphuric Acid",
    "Hydrochloric Acid",
    "Nitric Acid",
    "Sodium Hydroxide",
    "Ethanol",
    "Acetone",
    "Ammonia",
    "Methanol",
    "Hydrogen Peroxide",
    "Sodium Chloride"
]

departments = [
    "Production",
    "Quality Control",
    "Research",
    "Packaging",
    "Storage"
]

df = pd.DataFrame({
    "Chemical_ID": range(1001, 1001 + total_records),
    "Chemical_Name": np.random.choice(chemical_names, total_records),
    "Quantity_KG": np.random.randint(100, 50000, total_records),
    "Price_Per_KG": np.random.uniform(20, 500, total_records).round(2),
    "Department": np.random.choice(departments, total_records),
    "Purity_Percentage": np.random.uniform(85, 100, total_records).round(2),
    "Production_Date": pd.date_range(
        start="2026-01-01",
        periods=total_records,
        freq="h"
    )
})

df["Stock_Value"] = df["Quantity_KG"] * df["Price_Per_KG"]

print("\nCHEMICAL INDUSTRY DATABASE")
print(df.head(10))

print("\nDATABASE INFORMATION")
print(df.info())

print("\nTOTAL STOCK")
print(df["Quantity_KG"].sum(), "KG")

print("\nCHEMICAL-WISE STOCK")
chemical_report = df.groupby("Chemical_Name")["Quantity_KG"].sum()
print(chemical_report)

print("\nDEPARTMENT REPORT")
department_report = df.groupby("Department")["Stock_Value"].sum()
print(department_report)

print("\nLOW PURITY CHEMICALS")
low_purity = df[df["Purity_Percentage"] < 90]
print(low_purity.head(10))

print("\nHIGH VALUE STOCK")
high_value = df[df["Stock_Value"] > 1000000]
print(high_value.head(10))

print("\nSTATISTICAL REPORT")
print(df.describe())

df.to_csv("chemical_industry_database.csv", index=False)
chemical_report.to_csv("chemical_stock_report.csv")

print("\nDATABASE EXPORTED SUCCESSFULLY!")