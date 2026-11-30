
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



# Problem 20: Selection Sort

def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Example
arr = [64, 25, 12, 22, 11]

result = selection_sort(arr)

print("Sorted array:", result)


# Time Complexity: O(n^2)
# Space Complexity: O(1)



# Problem 21: Insertion Sort

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


# Example
arr = [12, 11, 13, 5, 6]

result = insertion_sort(arr)

print("Sorted array:", result)


# Time Complexity: O(n^2) worst case
# Best Case: O(n)
# Space Complexity: O(1)
