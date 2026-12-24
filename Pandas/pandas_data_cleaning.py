
import pandas as pd

# 1. Creating a DataFrame

data = {
    "Name": ["Aman", "Priya", "Rahul", "Neha", "Karan", "Aman"],
    "Age": [22, 25, None, 28, 24, 22],
    "Salary": [45000, None, 52000, 60000, None, 45000],
    "City": ["Delhi", "Mumbai", "Delhi", None, "Pune", "Delhi"]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# 2. Identifying Missing Values

print("\nMissing Values:")
print(df.isnull())

print("\nMissing Value Count:")
print(df.isnull().sum())

# 3. Handling Missing Values

df["Age"] = df["Age"].fillna(df["Age"].median())
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())
df["City"] = df["City"].fillna("Unknown")

print("\nDataFrame After Filling Missing Values:")
print(df)

# 4. Identifying and Removing Duplicate Records

print("\nDuplicate Records:")
print(df[df.duplicated()])

df = df.drop_duplicates()

print("\nDataFrame After Removing Duplicates:")
print(df)

# 5. String Operations

df["Name"] = df["Name"].str.strip().str.title()
df["City"] = df["City"].str.strip().str.title()

df["Name_Length"] = df["Name"].str.len()

print("\nDataFrame After String Cleaning:")
print(df)

# 6. Date and Time Operations

date_data = {
    "Employee": ["Aarav", "Meera", "Kabir", "Isha"],
    "Joining_Date": [
        "2022-03-15",
        "2021-07-10",
        "2023-01-20",
        "2020-11-05"
    ],
    "Promotion_Date": [
        "2025-03-15",
        "2024-07-10",
        "2025-01-20",
        "2024-11-05"
    ]
}

date_df = pd.DataFrame(date_data)

date_df["Joining_Date"] = pd.to_datetime(date_df["Joining_Date"])
date_df["Promotion_Date"] = pd.to_datetime(date_df["Promotion_Date"])

date_df["Joining_Year"] = date_df["Joining_Date"].dt.year
date_df["Joining_Month"] = date_df["Joining_Date"].dt.month_name()
date_df["Joining_Weekday"] = date_df["Joining_Date"].dt.day_name()

date_df["Promotion_Days"] = (
    date_df["Promotion_Date"] - date_df["Joining_Date"]
).dt.days

print("\nDate Analysis:")
print(date_df)

# 7. Reading and Writing CSV Files

df.to_csv("cleaned_employees.csv", index=False)

loaded_df = pd.read_csv("cleaned_employees.csv")

print("\nData Loaded From CSV:")
print(loaded_df)

# 8. Writing and Reading Excel Files

df.to_excel("cleaned_employees.xlsx", index=False)

excel_df = pd.read_excel("cleaned_employees.xlsx")

print("\nData Loaded From Excel:")
print(excel_df)