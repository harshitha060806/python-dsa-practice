class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Problem 9: Insert and Display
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

    # Problem 10: Insert at Beginning
    def insert_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Problem 10: Insert at End
    def insert_end(self, data):
        self.insert(data)

    # Problem 11: Delete a Node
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

    # Problem 12: Reverse a Linked List
    def reverse_list(self):
        previous = None
        current = self.head

        while current:
            next_node = current.next
            current.next = previous
            previous = current
            current = next_node

        self.head = previous


# Example 1: Create and Display
print("Problem 9: Create and Display")

ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)

ll.display()


# Example 2: Insert at Beginning and End
print("\nProblem 10: Insert at Beginning and End")

ll = LinkedList()

ll.insert_end(20)
ll.insert_end(30)
ll.insert_beginning(10)
ll.insert_end(40)

ll.display()


# Example 3: Delete a Node
print("\nProblem 11: Delete a Node")

ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)

print("Before deletion:")
ll.display()

ll.delete_node(30)

print("After deletion:")
ll.display()


# Example 4: Reverse a Linked List
print("\nProblem 12: Reverse a Linked List")

ll = LinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)

print("Original Linked List:")
ll.display()

ll.reverse_list()

print("Reversed Linked List:")
ll.display()


# Time Complexity:
# Insert at Beginning: O(1)
# Insert at End: O(n)
# Delete a Node: O(n)
# Reverse a Linked List: O(n)
# Display: O(n)

# Space Complexity:
# O(n) for storing the linked list
