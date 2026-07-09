 # --Analyze the time complexity of the following Python function. Explain your answer step by step.
 
 
def analyze_array(arr):

    n = len(arr)

    # Step 1
    for i in range(n):
        print(arr[i])

    # Step 2
    for i in range(n):
        for j in range(n):
            print(arr[i], arr[j])

    # Step 3
    i = 1
    while i < n:
        print(i)
        i = i * 2

    # Step 4
    for i in range(n):
        for j in range(i, n):
            print(arr[j])

    return True