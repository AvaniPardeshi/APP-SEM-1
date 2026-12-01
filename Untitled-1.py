class Employee:
    def __init__(self, emp_name, emp_id, basic_salary):
        self.emp_name = emp_name
        self.emp_id = emp_id
        self.basic_salary = basic_salary

        if basic_salary >= 80000:
            self.grade = "A"
        elif basic_salary >= 60000:
            self.grade = "B"
        elif basic_salary >= 40000:
            self.grade = "C"
        else:
            self.grade = "D"

    def display(self):
        print(self)

    def __str__(self):
        return f"Name: {self.emp_name}, ID: {self.emp_id}, Salary: {self.basic_salary}, Grade: {self.grade}"


class Company:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)

    def display_employees(self):
        for emp in self.employees:
            emp.display()


c = Company()

n = int(input("Enter number of employees: "))

for i in range(n):
    print("\nEnter employee details:")
    name = input("Enter employee name: ")
    emp_id = input("Enter employee ID: ")
    salary = float(input("Enter basic salary: "))

    e = Employee(name, emp_id, salary)
    c.add_employee(e)

print("\nEmployee Records:")
c.display_employees()