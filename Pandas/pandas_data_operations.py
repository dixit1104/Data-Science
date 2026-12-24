import pandas as pd

# 1. Creating a DataFrame

data = {
    "Name": ["Aman", "Rahul", "Priya", "Neha", "Karan", "Simran"],
    "Department": ["IT", "HR", "Finance", "IT", "Marketing", "HR"],
    "Age": [22, 25, 23, 24, 26, 22],
    "Salary": [45000, 38000, 52000, 60000, 42000, 48000],
    "City": ["Delhi", "Pune", "Mumbai", "Delhi", "Jaipur", "Pune"]
}

df = pd.DataFrame(data)

# 2. Selecting Data

print("Single Column:")
print(df["Name"])

print("\nMultiple Columns:")
print(df[["Name", "Salary"]])

print("\nUsing loc:")
print(df.loc[0:2, ["Name", "Salary"]])

print("\nUsing iloc:")
print(df.iloc[0:3, 0:3])

# 3. Filtering Data

print("\nSalary Greater Than 45000:")
print(df[df["Salary"] > 45000])

print("\nEmployees in IT Department:")
print(df[df["Department"] == "IT"])

print("\nEmployees With Salary Above 40000 and Age Below 25:")
print(df[(df["Salary"] > 40000) & (df["Age"] < 25)])

print("\nEmployees in IT or HR:")
print(df[df["Department"].isin(["IT", "HR"])])

# 4. Adding and Updating Columns

df["Annual_Salary"] = df["Salary"] * 12
df["Bonus"] = df["Salary"] * 0.10

df["Salary"] = df["Salary"] * 1.05

print("\nDataFrame After Adding and Updating Columns:")
print(df)

# 5. Deleting Columns

df.drop("Bonus", axis=1, inplace=True)

print("\nDataFrame After Deleting Bonus:")
print(df)

# 6. Sorting Data

print("\nEmployees Sorted by Salary:")
print(df.sort_values(by="Salary", ascending=False))

print("\nEmployees Sorted by Department and Salary:")
print(
    df.sort_values(
        by=["Department", "Salary"],
        ascending=[True, False]
    )
)

# 7. GroupBy and Aggregation

print("\nTotal Salary by Department:")
print(df.groupby("Department")["Salary"].sum())

print("\nAverage Salary by Department:")
print(df.groupby("Department")["Salary"].mean())

print("\nSalary Statistics by Department:")
print(
    df.groupby("Department")["Salary"].agg(
        ["sum", "mean", "min", "max", "count"]
    )
)

# 8. Merging DataFrames

department_data = {
    "Department": ["IT", "HR", "Finance", "Marketing"],
    "Manager": ["Arjun", "Meera", "Rohan", "Isha"]
}

department_df = pd.DataFrame(department_data)

merged_df = pd.merge(
    df,
    department_df,
    on="Department",
    how="left"
)

print("\nMerged DataFrame:")
print(merged_df)

# 9. Concatenating DataFrames

first_half = df.iloc[:3]
second_half = df.iloc[3:]

combined_df = pd.concat(
    [first_half, second_half],
    axis=0
).reset_index(drop=True)

print("\nConcatenated DataFrame:")
print(combined_df)