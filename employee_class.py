'''
Cinthya Calderon-Hernandez
CSMC 111
Spring 2026
Employee Class and Salary Calculation
'''

#Used ChaptGPT

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary_after_tax(self):
        tax_rate = 0.20
        return self.salary * (1 - tax_rate)


def create_employee(name, salary):
    try:
        salary = float(salary)

        if salary < 0:
            raise ValueError("Salary cannot be negative.")

        return Employee(name, salary)

    except ValueError as error:
        print(f"Error creating employee: {error}")
        return None


def display_employee(employee):
    try:
        if employee is None:
            raise ValueError("No valid employee object provided.")

        if not isinstance(employee, Employee):
            raise ValueError("Invalid employee object.")

        print(f"Employee: {employee.name}")
        print(f"Gross Salary: {employee.salary}")
        print(f"Salary After Tax: {employee.calculate_salary_after_tax()}")

    except ValueError as error:
        print(f"Error displaying employee: {error}")


# Create employee (test cases)
emp1 = create_employee("Alice", 50000)
display_employee(emp1)

print("\n--- Invalid Employee Test ---")
emp2 = create_employee("Bob", "fifty thousand")
display_employee(emp2)