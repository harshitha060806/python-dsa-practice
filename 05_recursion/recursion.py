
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
