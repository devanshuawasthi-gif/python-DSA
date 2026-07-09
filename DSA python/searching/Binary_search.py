# Function to perform Binary Search
def binary_search(arr, target):

    # First index of array
    left = 0

    # Last index of array
    right = len(arr) - 1

    # Continue searching while left index is less than or equal to right
    while left <= right:

        # Find middle index
        mid = (left + right) // 2

        # Check if middle element is the target
        if arr[mid] == target:

            # Target found
            return mid

        # If target is greater than middle element
        elif arr[mid] < target:

            # Ignore left half
            left = mid + 1

        # If target is smaller than middle element
        else:

            # Ignore right half
            right = mid - 1

    # Target not found
    return -1


# ---------------- Driver Code ----------------

# Sorted array (Binary Search works only on sorted arrays)
numbers = [5, 10, 15, 20, 25, 30, 35]

# Element to search
target = 25

# Call Binary Search function
result = binary_search(numbers, target)

# Print result
if result != -1:
    print("Element Found at Index:", result)
else:
    print("Element Not Found")