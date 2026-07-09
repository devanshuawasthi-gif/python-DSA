# Insertion Sort Function
def insertion_sort(arr):

    # Start from second element
    for i in range(1, len(arr)):

        # Current element
        key = arr[i]

        # Previous index
        j = i - 1

        # Shift larger elements to the right
        while j >= 0 and arr[j] > key:

            arr[j + 1] = arr[j]
            j -= 1

        # Insert current element
        arr[j + 1] = key

    return arr


# Driver Code
numbers = [12, 11, 13, 5, 6]

print("Before Sorting:", numbers)

insertion_sort(numbers)

print("After Sorting:", numbers)