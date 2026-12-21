
import numpy as np


# 1. Student Data and Marks

names = np.array(["A", "B", "C", "D", "E"])

subjects = np.array([
    "Mathematics", "Physics", "Chemistry",
    "Computer Science", "English"
])

# Each row represents a student and each column represents a subject.
marks = np.array([
    [85, 78, 92, 88, 76],
    [65, 72, 68, 75, 70],
    [90, 95, 89, 94, 91],
    [45, 55, 48, 60, 52],
    [78, 82, 75, 80, 85]
])


# 2. Student-wise Performance Analysis

# Calculate total and average marks for each student.
total_marks = np.sum(marks, axis=1)
average_marks = np.mean(marks, axis=1)

print("\nStudent-wise Performance")

for i in range(len(names)):
    print(f"Student {names[i]}: Total = {total_marks[i]}, Average = {average_marks[i]:.2f}")


# 3. Identifying the Topper

# Find the index of the student with the highest total marks.
topper_index = np.argmax(total_marks)

print("\nTopper")
print(f"Student: {names[topper_index]}")
print(f"Total Marks: {total_marks[topper_index]}")


# 4. Subject-wise Performance Analysis

# Calculate average, highest and lowest marks in each subject.
subject_average = np.mean(marks, axis=0)
subject_highest = np.max(marks, axis=0)
subject_lowest = np.min(marks, axis=0)

print("\nSubject-wise Performance")

for i in range(len(subjects)):
    print(
        f"{subjects[i]}: "
        f"Average = {subject_average[i]:.2f}, "
        f"Highest = {subject_highest[i]}, "
        f"Lowest = {subject_lowest[i]}"
    )


# 5. Pass and Fail Analysis

# A student must score at least 50 in every subject to pass all subjects.
passed_students = np.all(marks >= 50, axis=1)

# Identify students who failed at least one subject.
failed_students = np.any(marks < 50, axis=1)

print("\nPass and Fail Analysis")
print("Students who passed all subjects:", names[passed_students])
print("Students who failed at least one subject:", names[failed_students])

print("Total students passed:", np.sum(passed_students))
print("Total students failed:", np.sum(failed_students))


# 6. Missing Value Analysis

# Create a dataset containing missing marks represented by np.nan.
marks_with_missing = np.array([
    [85, 78, np.nan, 88, 76],
    [65, 72, 68, 75, 70],
    [90, 95, 89, 94, 91],
    [45, np.nan, 48, 60, 52],
    [78, 82, 75, 80, 85]
])

# Detect and count missing values.
missing_values = np.isnan(marks_with_missing)
missing_count = np.sum(missing_values)

print("\nMissing Value Analysis")
print("Missing value positions:\n", missing_values)
print("Total missing values:", missing_count)

# Calculate averages while ignoring missing values.
student_average = np.nanmean(marks_with_missing, axis=1)
subject_average = np.nanmean(marks_with_missing, axis=0)

print("Student-wise averages:", student_average)
print("Subject-wise averages:", subject_average)