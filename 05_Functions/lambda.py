# lambda funtion are anonymous, inline funtions
square = lambda x: x*x  
sum = lambda x, y: x+y
''''
as good as writing def sum(x ,y ):
return x + y,

def square(x):
    return x*x
'''
print(square(13))
print(sum(113, 42))

numbers = [1,2,3,4,5]
square = list(map(lambda x : x**2, numbers))
print(square)