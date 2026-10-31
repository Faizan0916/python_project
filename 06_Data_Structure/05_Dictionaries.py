# Dictionaries store key-value pairs and allow fast lookups

# marks = {"harry": 34, "jack": 45, "lily": 94}
# print(marks, type(marks)) 
# print(marks["lily"])

student = {"name": "Alice", "age": 21, "grade": "A"}
print(student["name"]) 
student["age"] = 22  # updating value
student["city"] = "New york" # adding new key value pair

print(student.keys())
print(student.values())
print(student.items())

student.pop("age")
print(student)

student.clear()
print(student)

# Dictionary Comprehensions
squares = {x : x**2 for x in range(5)}
print(squares)

table = {i : 5*i for i in range(1, 11)}
print(table)

'''
List -> Ordered, Mutable (storing sequence, dynamic data)
Tuple -> Ordered, Immutable(Fixed collextions, dictionary keys)
Set -> Unordered, Uniques(Removing duplicates, set operatoin)
Dictionary -> Key-Value Pairs (Fast lookups, structured data)
'''