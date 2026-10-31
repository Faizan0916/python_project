# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def first_name(self):
#         l = self.name.split(" ")
#         return l[0]

#     def set_first_name(self, first):
#         l = self.name.split(" ")
#         new_name = f"{first} {l[1]}"
#         self.name = new_name

# e = Employee("jack Doe", 3444)
# print(e.first_name())
# e.set_first_name("John")
# print(e.name)


class Person:
    def __init__(self, name):
        self._name = name 

    def get_name(self):
        return self._name

    def set_name(self, new_name):
        self._name = new_name

p = Person("Alice")
print(p.get_name())
p.set_name("Bob")
print(p.get_name())

# using #property (pythonic Approach)

class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, new_name):
        self._name = new_name

p = Person("Alice")
print(p.name)

p.name = "Bob"
print(p.name)


# @property.deleter: deletes a property here is an ex
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self): # Getter
        return self._name

    @name.setter   # Setter
    def name(self, new_name):
        self._name = new_name

    @name.deleter
    def name(self):
        del self._name


p = Person("Alice")
print(p.name)

del p.name
print(p.name)