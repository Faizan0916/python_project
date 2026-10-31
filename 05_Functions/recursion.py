def factorial(n):
    if n == 0:
        return 1
    else:
        return n*factorial(n-1)

print(factorial(6))

def fibonacci(n):
    if (n==0 or n==1):
        return n
    else:
        return fibonacci(n-2) + fibonacci(n-1)

print(fibonacci(7))