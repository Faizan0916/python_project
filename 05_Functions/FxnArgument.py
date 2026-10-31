# def add(a, b): # positional Argument
#     x = a + b
#     return x

# c = add(3, 5)
# print(c)

def great(name = "Guest"): # default argumnet pass kro ya na lrp
    return f"Hello, {name}!"
print(great())

# keyword Argument
def student(name , age):
    print(f"Name: {name}, Age: {age}")

student(age = 30, name="Bob")