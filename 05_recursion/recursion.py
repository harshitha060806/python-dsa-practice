
# Problem 22: Factorial Using Recursion

def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Example
num = 5

result = factorial(num)

print("Factorial:", result)


# Time Complexity: O(n)
# Space Complexity: O(n)



# Problem 23: Fibonacci Series Using Recursion

def fibonacci(n):
    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


# Example
n = 7

print("Fibonacci Series:")

for i in range(n):
    print(fibonacci(i), end=" ")


# Time Complexity: O(2^n) for the naive recursive approach
# Space Complexity: O(n)
