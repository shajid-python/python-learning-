class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last 
        self.pay = pay

    # 1. __repr__ is meant for developers (for debugging). 
    # It should ideally look like the code needed to recreate the object. 
    def __repr__(self):
        return f"Employee('{self.first}','{self.first}',{self.pay})"

    # 2.__str__ is meant for the end-user (what prints when you call print()).
    def __str__(self):
        return f"{self.first} {self.last} - ${self.pay}"

    # 3. __add__ lets us use the + operator on two objects!
    def __add__(self, other):
        return self.pay + other.pay


emp_1 = Employee('Shajid', 'khan', 50000)
emp_2 = Employee('Rahman', 'Khan', 60000)

# Testing __str__
print(emp_1)

# Testing __repr__ (repr() forces python to use the __repr__ method)
print(repr(emp_1))

# Testing __add__
print(emp_1 + emp_2)