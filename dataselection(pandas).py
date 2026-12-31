import pandas as pd

data = {
    "Name": ["Riya", "Rahul", "Aman", "Priya", "Sneha"],
    "Age": [19, 20, 21, 19, 22],
    "Marks": [85, 72, 90, 65, 95],
    "City": ["Pune", "Delhi", "Mumbai", "Pune", "Delhi"]
}

df = pd.DataFrame(data)

print(df)
print(df.loc[0])
print(df.loc[:, "Name"])
print(df.loc[:, ["Name", "Marks"]])
print(df.loc[df["Marks"] > 80])
print(df.loc[df["Marks"] > 80, ["Name", "Marks"]])
print(df.iloc[0])
print(df.iloc[0:3])
print(df.iloc[1, 2])
print(df.iloc[0:3, 0:2])
