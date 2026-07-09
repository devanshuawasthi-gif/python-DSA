#---> For clean the waste data ---> 



def clean(names):
    
    left = 0
    for right in range(1, len(names)):
        if names[right] != names[left]:
            left = left + 1
            names[left] = names[right]
            
    return left + 1

names = ["Aman", "Bhavana", "Chirag", "Chirag", "Divya"]
count = clean(names)
print(names[:count])


"""same name ? right moves , left stays, Register change does not different ? 
left forward , new name copy left new spot"""




#---> Example 2 --> 

def remove_duplicates(arr):
    if len(arr) == 0:
        return 0

    left = 0

    for right in range(1, len(arr)):
        if arr[left] != arr[right]:
            left += 1
            arr[left] = arr[right]

    return left + 1


arr = [1,1,2,2,3,3,4,5,5]

length = remove_duplicates(arr)

print("Length:", length)
print("Array:", arr[:length])