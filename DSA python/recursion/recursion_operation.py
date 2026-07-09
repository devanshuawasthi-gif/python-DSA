# ============================================
# PYTHON DSA - RECURSION ALL OPERATIONS
# ============================================

# -------------------------------
# 1. Print Numbers (1 to N)
# -------------------------------
def print_1_to_n(n):
    if n == 0:
        return
    print_1_to_n(n - 1)
    print(n)

print("1 to N:")
print_1_to_n(5)

# -------------------------------
# 2. Print Numbers (N to 1)
# -------------------------------
def print_n_to_1(n):
    if n == 0:
        return
    print(n)
    print_n_to_1(n - 1)

print("\nN to 1:")
print_n_to_1(5)

# -------------------------------
# 3. Sum of N Numbers
# -------------------------------
def sum_n(n):
    if n == 0:
        return 0
    return n + sum_n(n - 1)

print("\nSum =", sum_n(5))

# -------------------------------
# 4. Factorial
# -------------------------------
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial =", factorial(5))

# -------------------------------
# 5. Fibonacci Number
# -------------------------------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print("Fibonacci =", fibonacci(7))

# -------------------------------
# 6. Power (a^b)
# -------------------------------
def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)

print("Power =", power(2, 5))

# -------------------------------
# 7. Reverse String
# -------------------------------
def reverse_string(s):
    if len(s) == 0:
        return ""
    return reverse_string(s[1:]) + s[0]

print("Reverse =", reverse_string("Python"))

# -------------------------------
# 8. Palindrome Check
# -------------------------------
def palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return palindrome(s[1:-1])

print("Palindrome =", palindrome("madam"))

# -------------------------------
# 9. Count Digits
# -------------------------------
def count_digits(n):
    if n == 0:
        return 0
    return 1 + count_digits(n // 10)

print("Digits =", count_digits(12345))

# -------------------------------
# 10. Sum of Digits
# -------------------------------
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)

print("Digit Sum =", sum_digits(12345))

# -------------------------------
# 11. Product of Digits
# -------------------------------
def product_digits(n):
    if n < 10:
        return n
    return (n % 10) * product_digits(n // 10)

print("Digit Product =", product_digits(1234))

# -------------------------------
# 12. Reverse Number
# -------------------------------
def reverse_num(n, rev=0):
    if n == 0:
        return rev
    return reverse_num(n // 10, rev * 10 + n % 10)

print("Reverse Number =", reverse_num(12345))

# -------------------------------
# 13. Binary Search
# -------------------------------
def binary_search(arr, left, right, target):
    if left > right:
        return -1

    mid = (left + right) // 2

    if arr[mid] == target:
        return mid

    if arr[mid] > target:
        return binary_search(arr, left, mid - 1, target)

    return binary_search(arr, mid + 1, right, target)

arr = [2,4,6,8,10,12]
print("Binary Search =", binary_search(arr,0,len(arr)-1,10))

# -------------------------------
# 14. Tower of Hanoi
# -------------------------------
def tower(n, source, helper, destination):
    if n == 1:
        print(source, "->", destination)
        return

    tower(n - 1, source, destination, helper)
    print(source, "->", destination)
    tower(n - 1, helper, source, destination)

print("\nTower of Hanoi")
tower(3, "A", "B", "C")

# -------------------------------
# 15. GCD
# -------------------------------
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print("\nGCD =", gcd(24, 36))

# -------------------------------
# 16. Decimal to Binary
# -------------------------------
def decimal_binary(n):
    if n == 0:
        return ""
    return decimal_binary(n // 2) + str(n % 2)

print("Binary =", decimal_binary(10))

# -------------------------------
# 17. Linear Search
# -------------------------------
def linear_search(arr, index, target):
    if index == len(arr):
        return -1

    if arr[index] == target:
        return index

    return linear_search(arr, index + 1, target)

print("Linear Search =", linear_search([4,8,2,7],0,7))

# -------------------------------
# 18. Maximum Element
# -------------------------------
def maximum(arr, n):
    if n == 1:
        return arr[0]
    return max(arr[n - 1], maximum(arr, n - 1))

print("Maximum =", maximum([4,8,10,3,9],5))

# -------------------------------
# 19. Minimum Element
# -------------------------------
def minimum(arr, n):
    if n == 1:
        return arr[0]
    return min(arr[n - 1], minimum(arr, n - 1))

print("Minimum =", minimum([4,8,10,3,9],5))

# -------------------------------
# 20. Check Sorted Array
# -------------------------------
def is_sorted(arr, n):
    if n == 1:
        return True

    if arr[n - 1] < arr[n - 2]:
        return False

    return is_sorted(arr, n - 1)

print("Sorted =", is_sorted([1,2,3,4,5],5))

# -------------------------------
# 21. Count Occurrences
# -------------------------------
def count_occurrence(arr, index, target):
    if index == len(arr):
        return 0

    if arr[index] == target:
        return 1 + count_occurrence(arr, index + 1, target)

    return count_occurrence(arr, index + 1, target)

print("Occurrences =", count_occurrence([2,3,2,4,2],0,2))

# -------------------------------
# 22. Remove Character
# -------------------------------
def remove_char(s, ch):
    if len(s) == 0:
        return ""

    if s[0] == ch:
        return remove_char(s[1:], ch)

    return s[0] + remove_char(s[1:], ch)

print("Remove Character =", remove_char("banana","a"))

# -------------------------------
# 23. Count Zeros
# -------------------------------
def count_zero(n):
    if n == 0:
        return 1

    def helper(num):
        if num == 0:
            return 0

        if num % 10 == 0:
            return 1 + helper(num // 10)

        return helper(num // 10)

    return helper(n)

print("Zero Count =", count_zero(1020300))

# -------------------------------
# 24. Print Array
# -------------------------------
def print_array(arr, index):
    if index == len(arr):
        return

    print(arr[index], end=" ")
    print_array(arr, index + 1)

print("Array =", end=" ")
print_array([10,20,30,40],0)

print("\n")

# -------------------------------
# 25. Recursive Bubble Sort
# -------------------------------
def bubble_sort(arr, n):
    if n == 1:
        return

    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]

    bubble_sort(arr, n - 1)

arr = [5,3,8,1,2]
bubble_sort(arr,len(arr))
print("Bubble Sort =", arr)

# -------------------------------
# 26. Recursive Selection Sort
# -------------------------------
def selection_sort(arr, start):
    if start >= len(arr):
        return

    min_index = start

    for i in range(start + 1, len(arr)):
        if arr[i] < arr[min_index]:
            min_index = i

    arr[start], arr[min_index] = arr[min_index], arr[start]

    selection_sort(arr, start + 1)

arr = [9,5,2,7,1]
selection_sort(arr,0)
print("Selection Sort =", arr)