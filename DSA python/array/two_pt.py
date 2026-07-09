def find_two_numbers(numbers, target):
    left = 0
    right = len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]

        if total == target:
            return [numbers[left], numbers[right]]

        elif total > target:
            right -= 1

        else:
            left += 1

    return []

numbers =[1,3,5,6,4,5,9]     #---> numbers must be sorted
numbers.sort()   #----> if numbers are not in the sorted form
print(numbers)   #--->print the sorted number
print(find_two_numbers(numbers,11)) 
print(find_two_numbers(numbers,15))         
print(find_two_numbers(numbers,8))
print(find_two_numbers(numbers,4))
print(find_two_numbers(numbers,14))
print(find_two_numbers(numbers,9))
