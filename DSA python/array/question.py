"""    Write a Python program to perform the following operations:

Display all student marks.
Find the highest marks.
Find the lowest marks.
Calculate the total marks.
Calculate the average marks.
Count students scoring above the average.
Count students who failed (marks < 40).
Find the topper (highest marks).
Find the second highest marks.
Sort the marks in ascending order.
Sort the marks in descending order.   """




# -------------------------------
# Student Marks Analyzer
# -------------------------------

# Input array
marks = [78, 45, 90, 34, 67, 89, 55, 91]

# Display marks
print("Student Marks")
print(marks)

# Find highest marks
highest = max(marks)

# Find lowest marks
lowest = min(marks)

# Calculate total marks
total = sum(marks)

# Calculate average
average = total / len(marks)

# Count students above average
above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

# Count failed students
failed = 0

for mark in marks:
    if mark < 40:
        failed += 1

# Find second highest
unique_marks = list(set(marks))
unique_marks.sort()

second_highest = unique_marks[-2]

# Sort ascending
ascending = sorted(marks)

# Sort descending
descending = sorted(marks, reverse=True)

# Display Results
print("\nAnalysis Report")
print("------------------------")

print("Highest Marks :", highest)
print("Lowest Marks :", lowest)
print("Total Marks :", total)
print("Average Marks :", round(average,2))
print("Students Above Average :", above_average)
print("Failed Students :", failed)
print("Topper Marks :", highest)
print("Second Highest :", second_highest)

print("\nAscending Order")
print(ascending)

print("\nDescending Order")
print(descending)





