from collections import deque

class Queue:

    def __init__(self):
        self.items = deque()

    # Enqueue (Insert)
    def enqueue(self, item):
        self.items.append(item)
        print(item, "inserted into the queue.")

    # Dequeue (Delete)
    def dequeue(self):
        if self.is_empty():
            print("Queue is Empty.")
            return None
        return self.items.popleft()

    # Front Element
    def front(self):
        if self.is_empty():
            return None
        return self.items[0]

    # Rear Element
    def rear(self):
        if self.is_empty():
            return None
        return self.items[-1]

    # Check if Queue is Empty
    def is_empty(self):
        return len(self.items) == 0

    # Size of Queue
    def size(self):
        return len(self.items)

    # Display Queue
    def display(self):
        print("Queue (Front -> Rear):", list(self.items))


# ------------------ Driver Code ------------------

q = Queue()

print("Is Queue Empty?", q.is_empty())

print("\nEnqueue Operations")
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)

print("\nDisplay Queue")
q.display()

print("\nFront Element:", q.front())
print("Rear Element:", q.rear())

print("\nQueue Size:", q.size())

print("\nDequeue Operation")
print("Removed Element:", q.dequeue())

print("\nQueue After Dequeue")
q.display()

print("\nFront Element:", q.front())
print("Rear Element:", q.rear())

print("\nQueue Size:", q.size())

print("\nIs Queue Empty?", q.is_empty())

print("\nRemoving Remaining Elements")
print("Removed:", q.dequeue())
print("Removed:", q.dequeue())
print("Removed:", q.dequeue())

print("\nQueue After Removing All Elements")
q.display()

print("Is Queue Empty?", q.is_empty())

print("\nTrying to Dequeue from Empty Queue")
print("Removed:", q.dequeue())