#class : class is a blueprint or a template Eg. Form for an Exam that contains name,
# age electives, fathers name etc

# object : specific instance created from the template (clas..) Eg. Form 
# which contains the data for 

class Employee:
    company = "HP"

    def get_salary(self): # self is a way to refrence the object of the class whcih is being created

        # print(self)
        return 34000

e = Employee()
print(e.get_salary())

e2 = Employee()
print(e2.get_salary())

print(e2.company)