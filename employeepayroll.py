
from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name, employee_id):
        self.name = name
        self.employee_id = employee_id

    @abstractmethod
    def calculate_salary(self):
        pass

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary: ₹{self.calculate_salary():.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, name, employee_id, monthly_salary, bonus):
        super().__init__(name, employee_id)
        self.monthly_salary = monthly_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.monthly_salary + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, name, employee_id, hours, hourly_rate):
        super().__init__(name, employee_id)
        self.hours = hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours * self.hourly_rate


class PayrollSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)
        print("Employee added successfully!")

    def generate_payroll(self):
        print("\nEMPLOYEE PAYROLL REPORT")
        print("=" * 35)

        for employee in self.employees:
            employee.display_details()
            print("-" * 35)


payroll = PayrollSystem()

e1 = FullTimeEmployee("Rahul", 101, 40000, 5000)
e2 = PartTimeEmployee("Priya", 102, 80, 300)

payroll.add_employee(e1)
payroll.add_employee(e2)

payroll.generate_payroll()
