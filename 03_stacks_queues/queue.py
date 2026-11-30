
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



# Problem 16: Implement a Circular Queue

class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    def enqueue(self, data):
        if (self.rear + 1) % self.size == self.front:
            print("Queue is full")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = data

    def dequeue(self):
        if self.front == -1:
            print("Queue is empty")
            return

        value = self.queue[self.front]
        self.queue[self.front] = None

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

        return value

    def peek(self):
        if self.front == -1:
            return None

        return self.queue[self.front]

    def display(self):
        if self.front == -1:
            print("Queue is empty")
            return

        i = self.front

        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size

        print()


# Example
q = CircularQueue(5)

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)

print("Circular Queue:")
q.display()

print("Removed element:", q.dequeue())

q.enqueue(50)
q.enqueue(60)

print("Queue after operations:")
q.display()

print("Front element:", q.peek())


# Enqueue: O(1)
# Dequeue: O(1)
# Peek: O(1)
# Space Complexity: O(n)
