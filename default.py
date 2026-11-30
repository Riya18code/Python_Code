# Default argument demonstration
def student(name, age=20, course="B.Tech"):
    print("Name is:", name)
    print("Age is:", age)
    print("Course is:", course)

print("1st case (using default values):")
student("Riya")

print("\n2nd case (overriding default values):")
student("Aman", 22, "MCA")
