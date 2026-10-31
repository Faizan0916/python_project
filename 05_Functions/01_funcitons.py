# a = 3
# b = 4
# c = 5

# average = (a + b + c)/3.0
# print(average)


def average(a, b, c):
    d = (a + b + c)/3.0
    # print(d)
    return d # now it contain value in other variable

o1 = average(32, 40, 5)
o2 = average(4, 64, 23)

print(o1)
print(o2)

def student(name, age):
    print(f"Name: {name}, Age: {age}")

student(age = 30, name= "faiz")