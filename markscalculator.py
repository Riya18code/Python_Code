
print("===== STUDENT MARKS CALCULATOR =====")

# Take student details
name = input("Enter student name: ")

# Take marks
maths = int(input("Enter Maths marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

# Calculate total and percentage
total = maths + science + english
percentage = total / 3

# Display result
print("\n----- STUDENT RESULT -----")
print("Name:", name)
print("Total Marks:", total, "/ 300")
print("Percentage:", percentage, "%")

# Check result
if maths >= 35 and science >= 35 and english >= 35:
    print("Result: PASS")
else:
    print("Result: FAIL")
