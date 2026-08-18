m = int(input("Marks of Maths: "))
s = int(input("Marks of Science: "))
e = int(input("Marks of English: "))

# Print entered marks
print("Maths:", m)
print("Science:", s)
print("English:", e)

# Calculate totals
total_marks = m + s + e
average = total_marks / 3
percentage = (total_marks / 300) * 100

# Determine grade
if percentage >= 90:
    grade = "A+"
elif 80 <= percentage < 90:
    grade = "A"
elif 70 <= percentage < 80:
    grade = "B+"
elif 60 <= percentage < 70:
    grade = "B"
elif 50 <= percentage < 60:
    grade = "C"
elif 35 <= percentage < 50:
    grade = "D"
else:
    grade = "F"

# Output results
print("\nTotal Marks:", total_marks)
print("Average Marks:", average)
print("Percentage:", percentage, "%")
print("Grade:", grade)

if grade != "F":
    print("Result: PASS")
else:
    print("Result: FAIL")
