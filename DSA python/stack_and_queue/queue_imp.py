#---->> IMPORTENT METHOD OF qUEUE

#---> DOUBLE ENDED QUEUE O(1)

from collections import deque

queue = deque()

queue.append("Ravi")
queue.append("Priya")
queue.append("You")
queue.append("Karan")

first = queue.popleft()   #--> remove first element

print(first)
print(queue)

print(queue[0]) #--> display top element

print(len(queue))  #--> size

print(len(queue)== 0)  #--> return true if the stack is empty