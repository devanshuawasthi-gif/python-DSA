def complexity_demo(arr):
    """
    Program to demonstrate different time complexities.
    """

    n = len(arr)

    # ==========================================================
    # SECTION A : O(1)
    # ==========================================================
    print("First Element:", arr[0])

    # ==========================================================
    # SECTION B : O(log n)
    # ==========================================================
    print("\nSection B")

    i = 1

    while i < n:
        print(i)
        i = i * 2

    # ==========================================================
    # SECTION C : O(n)
    # ==========================================================
    print("\nSection C")

    for i in range(n):
        print(arr[i])

    # ==========================================================
    # SECTION D : O(n log n)
    # ==========================================================
    print("\nSection D")

    for i in range(n):

        j = 1

        while j < n:
            print(arr[i], j)
            j = j * 2

    # ==========================================================
    # SECTION E : O(n²)
    # ==========================================================
    print("\nSection E")

    for i in range(n):

        for j in range(n):

            print(arr[i], arr[j])

    # ==========================================================
    # SECTION F : O(n²)
    # ==========================================================
    print("\nSection F")

    for i in range(n):

        for j in range(i, n):

            print(i, j)

    # ==========================================================
    # SECTION G : O(n³)
    # ==========================================================
    print("\nSection G")

    for i in range(n):

        for j in range(n):

            for k in range(n):

                print(i, j, k)


# Driver Code
arr = [10, 20, 30, 40, 50]

complexity_demo(arr)