class Employee:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    # 1. GETTER: Access it like an attribute (no parantheses)
    @property
    def email(self):
        return f"{self.first}.{self.last}@email.com"

    @property
    def fullname(self):
        return f"{self.first} {self.last}"

    # 2. SETTER: Allows us to update first and last name by setting 'fullname'
    @fullname.setter 
    def fullname(self, name):
        first, last = name.split(' ')
        self.first = first
        self.last = last

    # 3.DELETER: Runs wen we use 'del emp.fullname'
    @fullname.deleter
    def fullname(self):
        print("Delete Name!")
        self.first = None
        self.last = None


# --- Testing the code ---
emp_1 = Employee('Shajid', 'Khan')

print("--- 1. Testing Getter ---")
print(emp_1.first)
print(emp_1.email)   # Notice: No parantheses! It acts like an attribute
print(emp_1.fullname)

print("\n--- 2. Testing Setter ---")
emp_1.fullname = "Abdul Rahman" # this calls the @fullname.setter
print(emp_1.first)    # Should now be 'Abdul'
print(emp_1.email)   # The email automatically updated

print("\n--- 3. Testing Deleter ----")
del emp_1.fullname     # This calls the @fullname.deleter
print(emp_1.first)     # Should print None