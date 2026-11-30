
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


# Problem 2: Find the Second Largest Element

def find_second_largest(arr):
    largest = float('-inf')
    second_largest = float('-inf')

    for num in arr:
        if num > largest:
            second_largest = largest
            largest = num
        elif num > second_largest and num != largest:
            second_largest = num

    if second_largest == float('-inf'):
        return -1

    return second_largest


# Example
arr = [10, 25, 8, 45, 15]

result = find_second_largest(arr)
print("Second largest element:", result)


# Time Complexity: O(n)
# Space Complexity: O(1)

