class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay

    def fullname(self): 
        return f"{self.first} {self.last}"

# Developer INHERITS from Employee
class Developer(Employee):
    # We use super().__init__() to let the Employee class handle the first,last and pay
    def __init__(self, first, last, pay, prog_lang):
        super().__init__(first, last, pay)
        self.prog_lang = prog_lang

# Manager INHERITS from Employee
class Manager(Employee):
    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees
    def add_emp(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def print_emps(self):
        for emp in self.employees:
            print('-->', emp.fullname())

# ----Testing the code-------
dev_1 = Developer('Shajid', 'Khan', 50000, 'Python')
dev_2 = Developer('Syam', 'Ranimekala', 60000, 'Java')

mgr_1 = Manager('Sai', 'Murali', 90000, [dev_1])

# Notice that even though developer didn't define fullname(),
# it inherited it from Employee!
print(dev_1.fullname())

print(mgr_1.fullname())
mgr_1.print_emps() # prints Shajid

# Add a new developer to the manager's team 
mgr_1.add_emp(dev_2)
print("\nAfter adding dev_2:")
mgr_1.print_emps()

# Check te programming language 
print(f"\nShajid knows {dev_1.prog_lang}")
