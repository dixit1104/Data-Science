
import pandas as pd

# 1. Creating a Series

marks = pd.Series(
    [85, 90, 78, 92, 88],
    index=["Aman", "Rahul", "Priya", "Neha", "Karan"]
)

print("Student Marks:")
print(marks)

# 2. Creating a DataFrame

data = {
    "Name": ["Aman", "Rahul", "Priya", "Neha", "Karan"],
    "Age": [20, 21, 20, 22, 21],
    "Marks": [85, 90, 78, 92, 88],
    "City": ["Delhi", "Mumbai", "Pune", "Delhi", "Mumbai"]
}

df = pd.DataFrame(data)

print("\nStudent DataFrame:")
print(df)

# 3. Accessing DataFrame Attributes

print("\nDataFrame Shape:", df.shape)
print("DataFrame Size:", df.size)
print("DataFrame Dimensions:", df.ndim)
print("DataFrame Columns:", df.columns)
print("DataFrame Index:", df.index)
print("Data Types:")
print(df.dtypes)

# 4. Inspecting DataFrame

print("\nFirst Five Rows:")
print(df.head())

print("\nLast Five Rows:")
print(df.tail())

print("\nDataFrame Information:")
df.info()

print("\nStatistical Summary:")
print(df.describe())