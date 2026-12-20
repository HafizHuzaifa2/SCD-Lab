
from functools import reduce

marks = [40, 55, 65, 30, 80, 45, 70, 90, 35, 60]

# Step 1: Increase marks by 5%
curved_marks = list(map(lambda x: x * 1.05, marks))

# Step 2: Extract passing marks
passing_marks = list(filter(lambda x: x >= 50, curved_marks))

# Step 3: Calculate average passing mark
total = reduce(lambda x, y: x + y, passing_marks)
average = total / len(passing_marks)

print("Original Marks:", marks)
print("Curved Marks:", curved_marks)
print("Passing Marks:", passing_marks)
print("Average Passing Mark:", average)
