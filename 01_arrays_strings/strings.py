
# Problem 5: Check Whether a String Is a Palindrome

def is_palindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True


# Example
text = "madam"

if is_palindrome(text):
    print("Palindrome")
else:
    print("Not a palindrome")


# Time Complexity: O(n)
# Space Complexity: O(1)
