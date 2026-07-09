# Selection Sort Function
def selection_sort(arr):

    # Traverse the array
    for i in range(len(arr)):

        # Assume current element is smallest
        min_index = i

        # Find actual smallest element
        for j in range(i+1, len(arr)):

            if arr[j] < arr[min_index]:
                min_index = j

        # Swap smallest element with current position
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Driver Code
numbers = [64, 25, 12, 22, 11]

print("Before Sorting:", numbers)

selection_sort(numbers)

print("After Sorting:", numbers)