import pandas as pd

data = {
    "Name": ["Riya", "Rahul", "Aman", "Priya", "Sneha"],
    "Age": [19, 20, 21, 19, 22],
    "Marks": [85, 72, 90, 65, 95],
    "City": ["Pune", "Delhi", "Mumbai", "Pune", "Delhi"]
}

df = pd.DataFrame(data)
print(df)
print(df.sort_values(by="Marks"))
print(df.sort_values(by="Marks", ascending=False))
print(df.sort_values(by="Age"))
print(df.sort_values(
    by=["City", "Marks"],
    ascending=[True, False]
))
top_students = df.sort_values(
    by="Marks",
    ascending=False
).head(3)

print(top_students)
#grouping
print(df.groupby("City")["Marks"].mean())
print(df.groupby("City")["Marks"].max())
print(df.groupby("City")["Name"].count())
result = df.groupby("City")["Marks"].agg(
    ["mean", "max", "min", "count"]
)

print(result)
result = df.groupby("City")[["Age", "Marks"]].mean()

print(result)