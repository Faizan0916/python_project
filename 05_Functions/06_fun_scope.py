def sum(a, b):
    # a and b are local variables
    c = a+b
    z = 1 # it creates a local variable called
    #z  which is destroyed after this funtion returns 
    return c

z = 8 # z is a global variable
print(sum(4, 6))
print(z)

def greet():
    z = 32  # local variable
    print("Hello")

# gloabl keyword is used to modify the globle variables

def sum(a, b):
    print("Hey I am summing")
    global z # please modify global z
    z = 0
    c = a+b
    return c

z = 3
print(sum(3, 12))
print(z)