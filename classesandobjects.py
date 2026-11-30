class student:
    def input(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def show(self):
        print("Name is:", self.name)
        print(f"Age of {self.name} is:", self.age)
        print("Gender is:", self.gender)

s = student()
s.input("riya", 19, "female")
s.show()
