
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


# Problem 3: Reverse an Array

def reverse_array(arr):
    left = 0
    right = len(arr) - 1

    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

    return arr


# Example
arr = [1, 2, 3, 4, 5]

result = reverse_array(arr)
print("Reversed array:", result)


# Time Complexity: O(n)
# Space Complexity: O(1)


# Problem 4: Remove Duplicates from an Array

def remove_duplicates(arr):
    result = []
    seen = set()

    for num in arr:
        if num not in seen:
            result.append(num)
            seen.add(num)

    return result


# Example
arr = [1, 2, 2, 3, 4, 4, 5]

result = remove_duplicates(arr)
print("Array after removing duplicates:", result)


# Time Complexity: O(n) average
# Space Complexity: O(n)



# Problem 8: Two Sum

def two_sum(arr, target):
    seen = {}

    for i in range(len(arr)):
        required = target - arr[i]

        if required in seen:
            return [seen[required], i]

        seen[arr[i]] = i

    return [-1, -1]


# Example
arr = [2, 7, 11, 15]
target = 9

result = two_sum(arr, target)
print("Indices:", result)


# Time Complexity: O(n) average
# Space Complexity: O(n)




