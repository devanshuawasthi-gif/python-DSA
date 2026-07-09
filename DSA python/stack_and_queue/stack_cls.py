class Stack:

    def __init__(self):
        self.items = []

    # Push Operation
    def push(self, item):
        self.items.append(item)
        print(item, "pushed into the stack.")

    # Pop Operation
    def pop(self):
        if self.is_empty():
            print("Stack is Empty.")
            return None
        return self.items.pop()

    # Peek Operation
    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    # Check if Stack is Empty
    def is_empty(self):
        return len(self.items) == 0

    # Size of Stack
    def size(self):
        return len(self.items)

    # Display Stack
    def display(self):
        print("Stack (Bottom -> Top):", self.items)


# ---------------- Driver Code ----------------

s = Stack()

print("Is Stack Empty?", s.is_empty())

print("\nPush Operations")
s.push(10)
s.push(20)
s.push(30)
s.push(40)

print("\nDisplay Stack")
s.display()

print("\nTop Element:", s.peek())

print("\nStack Size:", s.size())

print("\nPop Operation")
print("Removed Element:", s.pop())

print("\nStack After Pop")
s.display()

print("\nTop Element:", s.peek())

print("\nStack Size:", s.size())

print("\nIs Stack Empty?", s.is_empty())

print("\nRemoving Remaining Elements")
print("Removed:", s.pop())
print("Removed:", s.pop())
print("Removed:", s.pop())

print("\nStack After Removing All Elements")
s.display()

print("Is Stack Empty?", s.is_empty())

print("\nTrying to Pop from Empty Stack")
print("Removed:", s.pop())