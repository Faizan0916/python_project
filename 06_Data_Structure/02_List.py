# list are ordered, mutable(changable) collections of items

# numbers = [1, 2, 3, 4, 5]
# mixed = [43, "Hello, False, 4.5"]

# print(numbers[2:4])
# print(mixed[3])
# print(mixed[4])/

# List Methods
marks = [3, 5, 32, 5, 65]
print(marks)
marks.append(43)
print(marks)
marks.pop()
print(marks)
marks.insert(3, 4)
print(marks)
marks.reverse()
print(marks)
marks.sort()
print(marks)

# List Comprehensions(efficient list creation)
squared = [x**2 for x in range(5)]
print(squared)

table = [5*i for i in range(1, 11)]
print(table)