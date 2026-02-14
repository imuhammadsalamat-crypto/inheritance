class Employee:
    def calculate_salary(self): pass

class Manager(Employee):
    def calculate_salary(self): return "Base salary + management bonus"

class Director(Manager):  
    def calculate_salary(self): return f"{super().calculate_salary()} + stock options + executive bonus"

class PayrollSystem:
    def __init__(self):
        self.employee = Director()
    
    def process_payroll(self):
        print(self.employee.calculate_salary())

if __name__ == "__main__":
    PayrollSystem().process_payroll()