
# Problem 1: Find the Largest Element in an Array

def find_largest(arr):
    largest = arr[0]

    for i in range(1, len(arr)):
        if arr[i] > largest:
            largest = arr[i]

    return largest


# Example
arr = [10, 25, 8, 45, 15]

result = find_largest(arr)
print("Largest element:", result)


# Time Complexity: O(n)
# Space Complexity: O(1)
