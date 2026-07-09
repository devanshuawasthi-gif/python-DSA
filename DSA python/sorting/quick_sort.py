def quick_sort(arr):

    # Base case
    if len(arr) <= 1:
        return arr

    # Choose first element as pivot
    pivot = arr[0]

    # Elements smaller than pivot
    left = [x for x in arr[1:] if x <= pivot]

    # Elements greater than pivot
    right = [x for x in arr[1:] if x > pivot]

    # Recursive call
    return quick_sort(left) + [pivot] + quick_sort(right)


numbers = [8, 4, 7, 3, 10, 5]

print("Before:", numbers)

sorted_array = quick_sort(numbers)

print("After :", sorted_array)