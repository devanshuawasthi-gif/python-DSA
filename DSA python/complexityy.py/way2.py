def has_duplicates_fast(numbers):
    seen = set()  #empty set
    
    for number in numbers:
        if number in seen:
            return True
        seen.add(number)
        
    return False

numbers = [10,20,30,50,40,60,30]

result = has_duplicates_fast(numbers)

if result:
    print("duplicates found (fast)")    
    
else:
    print("No duplicates found")