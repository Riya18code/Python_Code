# Function with positional arguments
def employee(name, age, salary):
    print("name is:", name)
    print("age is:", age)
    print("salary is:", salary)

employee("riyal", 22, 10000000)


# Object-Oriented class demonstrating Access Modifiers (Public, Protected, Private)
class EmployeeAccount:
    def __init__(self):
        self.name = "amit"          # Public attribute
        self._salary = "80800000"   # Protected attribute (_ convention)
        self.__password = "ABC"     # Private attribute (__ name mangling)

    def get_password(self):
        return self.__password

e = EmployeeAccount()
print("Public attribute:", e.name)
print("Protected attribute:", e._salary)
print("Private attribute via getter:", e.get_password())
