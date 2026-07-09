marks = [ 22,65,56,89,87,66,23,45,66]

# ADD TO END 0(1)

"""marks.append(100)
print(marks)"""


# AT SPECIFIC POSITION 0(N)

"""marks.insert(2,55)
print(marks)"""


#access 0(1)

"""print(marks[0])
print(marks[2])
print(marks[-1])"""



# DELETE AT END O(1)


'''marks.pop()
print(marks)'''



# DELETE BY INDEX O(1)


"""marks.pop(2)
print(marks)"""



# REMOVE BY VALUE 


"""marks.remove(87)
print(marks)"""


# --> SLICING O(K)

"""print(marks[1:4])  #---> print the elements of index 1 to 4 
print(marks[::2]) """



# TRAVERSE BY LOOP 

"""for mark in marks:
    print(mark) """  #----> 1(left to right)
    
    
"""for i in range(len(marks)):
    print(i) """    #---> 2 (left to right)
    
    
    
    
# ---> TRAVERSE RIGHT TO LEFT


"""for mark in reversed(marks):
    print(mark)"""    #---> 1 way
    
    
"""for mark  in marks[::-1]:
    print(mark)"""  #---> 2
    

"""for i in range(len(marks) - 1, -1, -1):
    print(marks[i])"""   #---> 3


