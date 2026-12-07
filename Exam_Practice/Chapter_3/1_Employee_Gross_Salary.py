class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary


class SalaryEmployee(Employee):
    def calculate_gross_salary(self):
        hra = 0.20 * self.basic_salary
        da = 0.10 * self.basic_salary
        gross_salary = self.basic_salary + hra + da
        return gross_salary


name = input("Enter employee name: ")
basic_salary = float(input("Enter basic salary: "))
employee = SalaryEmployee(name, basic_salary)

print("Employee Name:", employee.name)
print("Gross Salary:", employee.calculate_gross_salary())
