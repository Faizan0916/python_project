# map funtion applies a given funtion to each itm of an iterable an d return an itearor that yields the results
numbers = [1,2 ,3 ,4 ,5 ,6, 7]

# squared_numbers = map(lambda x : x**2, numbers)
# print(list(squared_numbers))

def square(x):
    return x * x

new = list(map(square, numbers))
# print(new)

# Filter -> it filters the iterables based on a condition

# def is_greater_than_9(x):
    # if x > 9:
    #     return True
    # else:
    #     return False

a = [1, 2, 3, 4, 534, 645, 6 , 8, 0, 9, 54, 34]
# new = list(filter(is_greater_than_9, a))
new = list(filter(lambda x : x > 9, a))
# print(new)

numbers = [1,2,3,4,5,6,7,8,9]

even_numbers = filter(lambda x : x%2 == 0, numbers)
print(list(even_numbers))

even_numbers_lc = [x for x in numbers if x%2 == 0]
print(even_numbers_lc)

#example with none as function
values = [0, 1 ,[], "hello", "", None, True, False]
truth_values = filter(None, values)
# print(list(truth_values))

# Reduce -: so as to reduce the iterable to a single value reduce is not a build in funciton, int must e imported from teh functools moduel

# from functools import reduce

# numbers = [1, 2, 3, 4, 5, 6]

# def sum(a, b):
#     return a + b

# c = reduce(sum, numbers)
# print(c)

from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7]

sum_of_numbers = reduce(lambda x, y : x + y, numbers)
print(sum_of_numbers)

product_of_number = reduce(lambda x, y: x * y, numbers)
print(product_of_number)

# reduce with initializer
empty_list_sum = reduce(lambda x , y : x + y, [], 0)

total = 0
for x in numbers:
    total += x
print(total)