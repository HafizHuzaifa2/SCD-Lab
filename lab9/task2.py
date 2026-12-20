
import unittest

def reverse_string(s):
    return s[::-1]

def is_palindrome(p):
    p = p.replace(" ","").lower()
    return p == reverse_string(p)
    
def count_vowels(text):
    count = 0 
    vowels = "aeiou"

    for i in text.lower():
        if i in vowels:
            count += 1
    return count


class TestStringUtilities(unittest.TestCase):

    # reverse_string() corner cases

    def test_empty_string(self):
        self.assertEqual(reverse_string(""), "")

    def test_single_character(self):
        self.assertEqual(reverse_string("a"), "a")

    def test_spaces(self):
        self.assertEqual(reverse_string("hello world"), "dlrow olleh")

    def test_special_characters(self):
        self.assertEqual(reverse_string("hello@123!"), "!321@olleh")

    def test_unicode_characters(self):
        self.assertEqual(reverse_string("café"), "éfac")

    # is_palindrome() corner cases

    def test_empty_string_palindrome(self):
        self.assertTrue(is_palindrome(""))

    def test_single_character_palindrome(self):
        self.assertTrue(is_palindrome("a"))

    def test_palindrome_with_spaces(self):
        self.assertTrue(is_palindrome("nurses run"))

    def test_palindrome_with_mixed_case(self):
        self.assertTrue(is_palindrome("Madam"))

    def test_non_palindrome(self):
        self.assertFalse(is_palindrome("hello"))

    # def test_palindrome_with_special_characters(self):
    #     self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))

    # count_vowels() corner cases

    def test_empty_string_vowels(self):
        self.assertEqual(count_vowels(""), 0)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("rhythm"), 0)

    def test_all_vowels(self):
        self.assertEqual(count_vowels("aeiou"), 5)

    def test_uppercase_vowels(self):
        self.assertEqual(count_vowels("AEIOU"), 5)

    def test_mixed_case_vowels(self):
        self.assertEqual(count_vowels("Hello World"), 3)

    def test_special_characters_and_numbers(self):
        self.assertEqual(count_vowels("123@!"), 0)

    def test_repeated_vowels(self):
        self.assertEqual(count_vowels("aaaaaa"), 6)


if __name__ == "__main__":
    unittest.main()
