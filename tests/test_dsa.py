
# Python DSA Repository - Test Cases

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(ROOT / "01_arrays_strings"))
sys.path.insert(0, str(ROOT / "04_searching_sorting"))
sys.path.insert(0, str(ROOT / "05_recursion"))

from arrays import find_largest, find_second_largest, reverse_array, remove_duplicates, two_sum
from strings import is_palindrome, count_vowels_consonants, character_frequency
from searching import linear_search, binary_search
from sorting import bubble_sort, selection_sort, insertion_sort
from recursion import factorial, fibonacci, sum_n, reverse_string


class TestDSA(unittest.TestCase):

    # Array Tests
    def test_largest(self):
        self.assertEqual(find_largest([10, 20, 5, 40]), 40)

    def test_second_largest(self):
        self.assertEqual(find_second_largest([10, 20, 5, 40]), 20)

    def test_reverse_array(self):
        self.assertEqual(reverse_array([1, 2, 3]), [3, 2, 1])

    def test_remove_duplicates(self):
        self.assertEqual(remove_duplicates([1, 2, 2, 3]), [1, 2, 3])

    def test_two_sum(self):
        self.assertEqual(two_sum([2, 7, 11, 15], 9), [0, 1])

    # String Tests
    def test_palindrome(self):
        self.assertTrue(is_palindrome("madam"))

    def test_vowels_consonants(self):
        self.assertEqual(count_vowels_consonants("Hello"), (2, 3))

    def test_character_frequency(self):
        self.assertEqual(character_frequency("hello"), {
            'h': 1, 'e': 1, 'l': 2, 'o': 1
        })

    # Searching Tests
    def test_linear_search(self):
        self.assertEqual(linear_search([10, 20, 30], 20), 1)

    def test_binary_search(self):
        self.assertEqual(binary_search([10, 20, 30, 40], 30), 2)

    # Sorting Tests
    def test_bubble_sort(self):
        self.assertEqual(bubble_sort([5, 3, 1]), [1, 3, 5])

    def test_selection_sort(self):
        self.assertEqual(selection_sort([4, 2, 3]), [2, 3, 4])

    def test_insertion_sort(self):
        self.assertEqual(insertion_sort([5, 2, 4]), [2, 4, 5])

    # Recursion Tests
    def test_factorial(self):
        self.assertEqual(factorial(5), 120)

    def test_fibonacci(self):
        self.assertEqual(fibonacci(6), 8)

    def test_sum_n(self):
        self.assertEqual(sum_n(5), 15)

    def test_reverse_string(self):
        self.assertEqual(reverse_string("python"), "nohtyp")


if __name__ == "__main__":
    unittest.main()
