
# Problem 26: Create a Binary Tree

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Create Binary Tree
root = Node(10)

root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

root.right.left = Node(60)
root.right.right = Node(70)


# Display the Binary Tree
def display(root):
    if root is None:
        return

    print(root.data, end=" ")
    display(root.left)
    display(root.right)


print("Binary Tree:")
display(root)


# Time Complexity: O(n)
# Space Complexity: O(h) for recursive traversal





# Problem 27: Inorder Traversal

def inorder(root):
    if root is None:
        return

    inorder(root.left)
    print(root.data, end=" ")
    inorder(root.right)


# Example
root = Node(10)

root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

root.right.left = Node(60)
root.right.right = Node(70)

print("Inorder Traversal:")
inorder(root)


# Time Complexity: O(n)
# Space Complexity: O(h)




# Problem 28: Preorder Traversal

def preorder(root):
    if root is None:
        return

    print(root.data, end=" ")
    preorder(root.left)
    preorder(root.right)


# Example
root = Node(10)

root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

root.right.left = Node(60)
root.right.right = Node(70)

print("Preorder Traversal:")
preorder(root)


# Time Complexity: O(n)
# Space Complexity: O(h)



# Problem 29: Postorder Traversal

def postorder(root):
    if root is None:
        return

    postorder(root.left)
    postorder(root.right)
    print(root.data, end=" ")


# Example
root = Node(10)

root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

root.right.left = Node(60)
root.right.right = Node(70)

print("Postorder Traversal:")
postorder(root)


# Time Complexity: O(n)
# Space Complexity: O(h)
