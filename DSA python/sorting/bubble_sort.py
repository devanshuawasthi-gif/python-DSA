# Bubble Sort Function
def bubble_sort(arr):

    # Length of the array
    n = len(arr)

    # Outer loop for number of passes
    for i in range(n):

        # Inner loop compares adjacent elements
        # n-i-1 because the last i elements are already sorted
        for j in range(0, n-i-1):

            # If left element is greater than right element
            if arr[j] > arr[j+1]:

                # Swap both elements
                arr[j], arr[j+1] = arr[j+1], arr[j]

    # Return sorted array
    return arr


# Driver Code
numbers = [5, 3, 8, 4, 2]

print("Before Sorting:", numbers)

bubble_sort(numbers)

print("After Sorting:", numbers)