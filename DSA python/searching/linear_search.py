# Function to perform Linear Search
def linear_search(arr, target):

    # Loop through every index of the array
    for i in range(len(arr)):

        # Check if current element is equal to target
        if arr[i] == target:

            # Element found, return its index
            return i

    # If loop finishes, element was not found
    return -1


# ---------------- Driver Code ----------------

# List in which we want to search
numbers = [10, 25, 30, 45, 50]

# Element to search
target = 45

# Call the function
result = linear_search(numbers, target)

# Check result
if result != -1:
    print("Element Found at Index:", result)
else:
    print("Element Not Found")