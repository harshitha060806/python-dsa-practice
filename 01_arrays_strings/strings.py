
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



# Problem 6: Count Vowels and Consonants

def count_vowels_consonants(s):
    vowels = 0
    consonants = 0

    for ch in s.lower():
        if ch.isalpha():
            if ch in "aeiou":
                vowels += 1
            else:
                consonants += 1

    return vowels, consonants


# Example
text = "Hello World"

v, c = count_vowels_consonants(text)

print("Vowels:", v)
print("Consonants:", c)


# Time Complexity: O(n)
# Space Complexity: O(1)


# Problem 7: Character Frequency in a String

def character_frequency(s):
    frequency = {}

    for ch in s:
        if ch != " ":
            if ch in frequency:
                frequency[ch] += 1
            else:
                frequency[ch] = 1

    return frequency


# Example
text = "programming"

result = character_frequency(text)

print("Character frequency:", result)



# Problem 8: Two Sum

def two_sum(arr, target):
    seen = {}

    for i in range(len(arr)):
        required = target - arr[i]

        if required in seen:
            return [seen[required], i]

        seen[arr[i]] = i

    return [-1, -1]


# Example
arr = [2, 7, 11, 15]
target = 9

result = two_sum(arr, target)
print("Indices:", result)


# Time Complexity: O(n) average
# Space Complexity: O(n)



# Time Complexity: O(n) average
# Space Complexity: O(k)

