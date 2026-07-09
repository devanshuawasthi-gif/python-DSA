def merge_sort(arr):

    # Base case
    if len(arr) > 1:

        # Find middle index
        mid = len(arr) // 2

        # Divide array into left and right halves
        left = arr[:mid]
        right = arr[mid:]

        # Sort left half
        merge_sort(left)

        # Sort right half
        merge_sort(right)

        i = j = k = 0

        # Merge the two sorted halves
        while i < len(left) and j < len(right):

            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1

        # Copy remaining elements of left array
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        # Copy remaining elements of right array
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


numbers = [38, 27, 43, 3, 9, 82, 10]

print("Before:", numbers)

merge_sort(numbers)

print("After :", numbers)