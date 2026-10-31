# class Animal: # parent class (superclasss)
#     location = "Australila"
#     def __init__(self, name):
#         self.name = name

#     def speak(self):
#         print("Generic Animal Sound")

# class Dog(Animal):  # this is how inheritance takes place
#     def speak(self):
#         super.speak() # WE aer using the speak funtion of the parent calss
#         print("Woof!")

# class Cat(Animal):
#     def speak(self):
#         print("Meaw")

# my_dog = Dog("Rover")
# mt_cat = Cat("Fluffy")

# print(my_dog.name) # Rover
# print(mt_cat.name)

# my_dog.speak()
# mt_cat.speak()

# a = Animal("Dog")
# a.speak()

# d = Dog("Bruno")
# d.speak()
# print(d.location)

class Person:
    def __init__(self, name , age):
        self.name = name 
        self._age = age 

    def get_age(self):  # getter for age
        return self._age

    def set_age(self, new_age): # setter for age 
        if new_age >= 0 and new_age <= 150: # validation
            self._age = new_age
        else:
            print("Invalid age:")

person = Person("Alice", 49)
print(person.get_age()) # 49

person.set_age(25)
print(person.get_age())


    