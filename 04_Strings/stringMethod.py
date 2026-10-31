# s = "Harry" #strings are immutable

# name[0] = "r" #you cannot do this
# a  = len(s)
# print(a)
# print(s.upper(), s)
# print(s.capitalize())
# print(s.title())

# text = " hello world "
# print(text.strip())
# print(text.lstrip())
# print(text.rstrip())

# text = "python is fun"
# print(text.find("is"))
# print(text.replace("fun", "awesome"))

# text = "apple, banana, orange"
# fruits = text.split(",") # convert into list
# print(fruits)

# new_text = "-".join(fruits)
# print(new_text)


# text = "python123"
# print(text.isalpha())
# print(text.isdigit())
# print(text.isalnum())
# print(text.isspace())

text = "Hello, python!"
print(len(text))

print(ord('A'))
print(chr(65))

name = "Alice"
age = 20
print("My name is {} and I and {} year old, format(name , age)")
print(f"My name is {name} and I am {age} years old")