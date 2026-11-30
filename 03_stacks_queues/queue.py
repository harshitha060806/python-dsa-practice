
# Problem 15: Implement Queue Using a List

class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, data):
        self.queue.append(data)

    def dequeue(self):
        if not self.queue:
            print("Queue is empty")
            return

        return self.queue.pop(0)

    def peek(self):
        if not self.queue:
            return None

        return self.queue[0]

    def display(self):
        print(self.queue)


# Example
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)

print("Queue:")
q.display()

print("Front element:", q.peek())

print("Removed element:", q.dequeue())

print("Queue after dequeue:")
q.display()


# Enqueue: O(1) amortized
# Dequeue: O(n)
# Peek: O(1)
# Space Complexity: O(n)
