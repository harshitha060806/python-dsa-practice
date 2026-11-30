
# Problem 13: Implement Stack Using a List

class Stack:
    def __init__(self):
        self.stack = []

    def push(self, data):
        self.stack.append(data)

    def pop(self):
        if not self.stack:
            print("Stack is empty")
            return

        return self.stack.pop()

    def peek(self):
        if not self.stack:
            return None

        return self.stack[-1]

    def display(self):
        print(self.stack)


# Example
s = Stack()

s.push(10)
s.push(20)
s.push(30)

print("Stack:")
s.display()

print("Top element:", s.peek())

print("Popped element:", s.pop())

print("Stack after pop:")
s.display()


# Push: O(1) amortized
# Pop: O(1)
# Peek: O(1)
# Space Complexity: O(n)
