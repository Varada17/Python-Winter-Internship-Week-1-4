# Program to analyse marks of 10 students using lists

names = []
marks = []

# Accept names and marks of 10 students
for i in range(10):
    name = input(f"Enter name of student {i+1}: ")
    mark = float(input(f"Enter marks of {name}: "))

    names.append(name)
    marks.append(mark)

# Calculate highest, lowest and average marks
highest = max(marks)
lowest = min(marks)
average = sum(marks) / len(marks)

# Find topper and lowest scorer
topper_index = marks.index(highest)
lowest_index = marks.index(lowest)

# Count students scoring above average
above_average = 0

for mark in marks:
    if mark > average:
        above_average += 1

# Display results
print("\n----- STUDENT PERFORMANCE REPORT -----")

print("Topper:", names[topper_index], "-", highest)
print("Lowest Scorer:", names[lowest_index], "-", lowest)
print("Class Average:", round(average, 2))
print("Students Scoring Above Average:", above_average)
