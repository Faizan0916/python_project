# args - > allow you to pass a svariable number of positional arguments 
# kwargs : allow you to pass a vaiable number of keyqord arguments

# def my_funtion(*args):
#     print(type(args)) # <class 'tuple'>
#     for arg in args:
#         print(arg)

# my_funtion(1, 2, 3, "Hello")
# my_funtion() ## no output empty tuple
# my_funtion("A", "B")

# kwargs collects any extra keyword arguments passed toa funtion into a dictionary,
# again kwargs is the conventinal name nut you could use any valid variable name preceded by two astrisks

# def my_function(**kwargs):
#     print(type(kwargs))
#     for key, value in kwargs.items():
#         print(f"{key} : {value}")


# my_function(name = "Alice", age = 30, city = "New York")

# my_function()

# my_function(a = 1, b = 2)

def marks(**kwargs):
    #kwargs is a dictiomary with all the key value pairs which were passed to marks
    for item in kwargs.keys():
        print(f"The marks of {item} are {kwargs[item]}")

marks(harry = 32, alex = 434, joe = 423, marie = 33)