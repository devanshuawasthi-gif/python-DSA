  #---> o(n^2) ---> 
  
  
  
def find_duplicates(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i != j and numbers[i] == numbers[j]:
                return True
    
    return False

numbers = [10,20,32,65,65,85,95,62,12,62,662,62,6,0,5,355,316,23]
        
result = find_duplicates(numbers)

if result:
    print("Duplicates found")
    
else:
    print("Duplicates not found")