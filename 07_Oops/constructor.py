class Employee:
    company = "Asus" # this is a class attribute
    def __int__(self, salary, name, bond, company): # constructor
        self.salary = salary
        self.name = name
        self.bond = bond
        self.company = company  

    def get_salary(self):
        return self.salary

    def get_info(self):
        print(f"The name of the employee is {self.name}, salary is {self.salary}, the bond is for {self.bond} years..")

e1 = Employee(34000, "jon Doe", 4)
print(e1.get_salary()) # will always print attribute whenever present
# e1.get_info()

print(Employee.company) 
# Object introspection
print(dir(e1))
