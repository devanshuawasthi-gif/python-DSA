def factorial(n):
    # Base Case
    if n == 0 or n == 1:
        return 1

    # Recursive Case
    return n * factorial(n - 1)

# Driver Code
num = 5
print("Factorial =", factorial(10))    


#--> IT RUN VALID UNTILL NUMBER 9999