# tuples are ordered but immutable collections(cannot be changed after creation)

a = (2, 3, 44, 14)

print(a)
print(a[2])
single_element = (3, ) # tuple with one element required a comma
print(single_element)

# Tuple unpacking
tu = (3, 2, 3, 3, 2, 3, 3, 3,  45)

# a, b, c = tu
# print(a, b, c)
print(tu.count(2))
print(tu.index(2))


'''
faster than lists(since they are immutable)
used as dictionary keys (since they are hashable)
safe from unintended modifications
'''