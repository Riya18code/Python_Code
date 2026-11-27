import pandas as pd

orders = pd.DataFrame({
    "Order_ID": [1, 2, 3, 4],
    "Customer": ["Riya", "Aman", "Priya", "Karan"],
    "Amount": [5000, 3000, 8000, 2000]
})

customers = pd.DataFrame({
    "Customer": ["Riya", "Aman", "Priya", "Karan"],
    "City": ["Pune", "Mumbai", "Pune", "Nashik"]
})
df= pd.merge(orders, customers, on="Customer")
print(df)
print("\n")

print(df.groupby("City")["Amount"].sum())
print(df.groupby("Customer")["Amount"].mean())

