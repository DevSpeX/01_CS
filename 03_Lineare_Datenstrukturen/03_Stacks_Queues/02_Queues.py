print("\n--- Queue Implementation ---\n")

# Option 1: deque aus collections nutzen

from collections import deque

my_queue = deque()

my_queue.append("A") 
my_queue.append("B")
my_queue.append("C")

print("queue:", list(my_queue))
print("peek:", my_queue[0]) 
print("dequeue:", my_queue.popleft())
print("size:", len(my_queue))
print("is empty:", len(my_queue) == 0)
print("queue after dequeue:", list(my_queue))

print()

# Option 2: Queue selbst erstellen

class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, item):
        self.items.append(item) 

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self.items.popleft()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def __str__(self):
        return f"Queue({list(self.items)})"

queue = Queue()

queue.enqueue("A")
queue.enqueue("B")
queue.enqueue("C")

print("queue:", queue)
print("peek:", queue.peek())
print("dequeue:", queue.dequeue())
print("queue after dequeue:", queue)
