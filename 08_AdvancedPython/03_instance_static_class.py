class Employee:
    company = "Hp"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Instance method(default)
    def print_info(self):
        info = f"The name is {self.name} and the salary is {self.salary}"
        print(info)

    # static method 
    @staticmethod
    def sum(a, b):
        return a+b

    #class methodn
    @classmethod
    def print_company(cls):
        print(cls.company)

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

   

e1 = Employee("Jack", 2333)
e2 = Employee("Jill", 3455)
print(Employee.company)
# print(Employee.name)  # this will throw an error
# e1.print_info()
# e2.print_info()

# print(e2.sum(4,7))

# e1.print_company()
# e1.change_company("Accer")
# e1.print_company()

print(Employee.company)
e1.change_company("Acer")
print(Employee.company)