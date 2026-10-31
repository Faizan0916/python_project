# number = int(input("Enter a number : "))

# if(number > 0):
#     print("Positive")
# elif(number < 0):
#     print("Negative")
# else:
#     print("Zero")

# age = int(input("Enter your age : "))

# if(age >= 18):
#     print("You are eligible to vote");
# else:
#     print("Not eligible to vote")

# num = int(input("Enter a number : "))

# if(num%2 == 0):
#     print("Even")
# else:
#     print("Odd")

# day = int(input("Enter a day number (1- 7) : "))

# match day:
#     case 1:
#         print("Sunday")
#     case 2:
#         print("Mondat")
#     case 3:
#         print("Tuesday")
#     case 4:
#         print("Wednesday")
#     case 5:
#         print("Thursday")
#     case 6:
#         print("Friday")
#     case 7:
#         print("Saturday")
#     case _:
#         print("Enter Wrong day number")


a = int(input("Enter first number : "))
b = int(input("Enter second number : "))
operation = int(input("Enter operation : "))

match operation:
    case "+":
        print("a + b = ", a+b)
    case "-":
        print("a - b = ", a-b)
    case "*":
        print("a * b = ", a*b)
    case "/":
        print("a / b = ", a/b)