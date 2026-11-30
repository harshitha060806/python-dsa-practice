
# Problem 19: Bubble Sort

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# Example
arr = [5, 3, 8, 4, 2]

result = bubble_sort(arr)

print("Sorted array:", result)


# Time Complexity: O(n^2) worst case
# Best Case: O(n)
# Space Complexity: O(1)
