# while True:
#     try:
#         a = int(input("Enter number 1 : "))
#         b = int(input("Enter number 2 : "))

#         print(f"The division is {a / b}")

#     except ValueError:
#         print("Please don't perform bad typecasts ")

#     except ZeroDivisionError:
#         print("Hey dont divide by zero")

#     except Exception as e:
#         print("Some error occured!", e)

# using else and finally

# try:
#     file = open("file.txt", "r")
#     content = file.read()

# except FileNotFoundError:
#     print("File not found")
# else:
#     print("File read successfully")
#     print(f"File contents:\n{content}")

# # finally:
# #     file.close() # Ensures the file is closed no matter what


# finally always executed

def divide(a,b):
    try:
        c = a/b
        print(c)
        return c

    except Exception as e:
        print(e)
        return None

    # This is always executed no matter if try completely exuecute sor not 
    finally:
        print("This is always executed")

a = int(input("Enter number 1 : "))
b = int(input("Enter number 3 : "))

divide(a, b)
        