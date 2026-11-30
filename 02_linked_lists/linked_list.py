
# Problem 9: Create and Display a Singly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# Example
ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)

print("Linked List:")
ll.display()


# Insertion Time Complexity: O(n)
# Display Time Complexity: O(n)
# Space Complexity: O(n)



# Problem 10: Insert at Beginning and End

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# Example
ll = LinkedList()

ll.insert_end(20)
ll.insert_end(30)
ll.insert_beginning(10)
ll.insert_end(40)

# Problem 11: Delete a Node from a Linked List

def delete_node(self, key):
    current = self.head

    if current is None:
        return

    if current.data == key:
        self.head = current.next
        return

    while current.next:
        if current.next.data == key:
            current.next = current.next.next
            return

        current = current.next


# Example
ll = LinkedList()

ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)
ll.insert_end(40)

print("Before deletion:")
ll.display()

ll.delete_node(30)

print("After deletion:")
ll.display()


# Time Complexity: O(n)
# Space Complexity: O(1)


print("Linked List:")
ll.display()


# Problem 12: Reverse a Singly Linked List

def reverse_list(self):
    previous = None
    current = self.head

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    self.head = previous


# Example
ll = LinkedList()

ll.insert_end(10)
ll.insert_end(20)
ll.insert_end(30)
ll.insert_end(40)

print("Original Linked List:")
ll.display()

ll.reverse_list()

print("Reversed Linked List:")
ll.display()


# Time Complexity: O(n)
# Space Complexity: O(1)



# Beginning Insertion: O(1)
# End Insertion: O(n)
# Space Complexity: O(1) auxiliary per insertion
