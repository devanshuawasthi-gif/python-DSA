class Stack:
    
    def __init__(self):
        self.items = []  #--> internal list
        
    def push(self, item) :
        self.items.append(item)
        
    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()
    
    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]
    
    def is_empty(self):
        return len(self.items)
    
    def size(self):
        return len(self.items)
    
    def display(self):
        print("Stack (top > bottom):", self.items[:-1])
        
s = Stack()
s.push(10)
s.push(20)
s.push(30)
    
print("after pushing")
s.display()

print("TOp element",s.peek()) 
print("popped element",s.pop())   
print("after pop element",s.display())   
print("size of element",s.size())   
print("is stack  is empty",s.is_empty())   
