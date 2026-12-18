
import numpy as np


# 1. GENERATING RANDOM NUMBERS

# Generate 10 random integers between 1 and 100 (both included).
random_numbers = np.random.randint(1, 101, size=10)
print("Random Integers:", random_numbers)

# Generate 5 random decimal values between 0 and 1.
random_decimals = np.random.rand(5)
print("Random Decimals:", random_decimals)


# 2. GENERATING REPRODUCIBLE RANDOM NUMBERS

# Setting a seed ensures that the same random numbers
# are generated every time the code is executed.
np.random.seed(42)

random_values = np.random.randint(1, 101, size=5)
print("\nReproducible Random Numbers:", random_values)


# 3. CREATING AN ARRAY WITH MISSING VALUES

# np.nan represents a missing numerical value in NumPy.
marks = np.array([45, 80, np.nan, 90, 65, np.nan, 75])

print("\nStudent Marks:", marks)


# 4. DETECTING AND COUNTING MISSING VALUES

# np.isnan() returns True for missing values and False otherwise.
missing_values = np.isnan(marks)
print("Missing Value Positions:", missing_values)

# Count the total number of missing values in the array.
missing_count = np.sum(missing_values)
print("Total Missing Values:", missing_count)


# 5. PERFORMING CALCULATIONS WITH MISSING VALUES

# Normal mean calculation returns NaN if the array contains NaN.
print("Mean of Marks:", np.mean(marks))

# These functions ignore NaN values while performing calculations.
print("Mean Without Missing Values:", np.nanmean(marks))
print("Maximum Marks:", np.nanmax(marks))
print("Minimum Marks:", np.nanmin(marks))
print("Sum of Marks:", np.nansum(marks))


# 6. ANALYSING STUDENT PERFORMANCE USING BOOLEAN INDEXING

# Generate marks for 20 students, ranging from 0 to 100.
student_marks = np.random.randint(0, 101, size=20)
print("\nStudent Marks:", student_marks)

# Select students who scored 50 or more marks.
passed_students = student_marks[student_marks >= 50]

# Select students who scored less than 50 marks.
failed_students = student_marks[student_marks < 50]

print("Passed Students' Marks:", passed_students)
print("Failed Students' Marks:", failed_students)

# Count the number of students in each category.
print("Number of Passed Students:", len(passed_students))
print("Number of Failed Students:", len(failed_students))