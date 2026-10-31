''' 
a decorator is simply a callable that takes another function as a an argument
and returns a replacemnet funtion. The replacement funtion typically extends
or alters the behavior of the original function
'''

def my_decorator(func):
    def wrapper():
        print("Something is happening before the funtion is call")
        func()
        print("Somethign is happening after the function is called")

    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

# say_hello()
# f = my_decorator(say_hello)
# f()


# Using Decorators with Arguments

def repeat(n):
    def decorator(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hello, {name}!")
'''
It replace the function greet with this
def decorator(func):
        def wrapper(a):
            for i in range(n):
                func(a)
        return wrapper
'''

greet("World")


# Chaining Multiple Decorator
def uppercase(func):
    def wrapper():
        return func().upper()
    return wrapper

def exclaim(func):
    def wrapper():
        return func() + "!!!"
    return wrapper

@uppercase
@exclaim
def greet():
    return "hello"

print(greet())