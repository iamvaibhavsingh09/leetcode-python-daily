"""
LeetCode: 125
Title: Valid Palindrome
Difficulty: Easy

"""

class Solution:
    def isPalindrome(self, s: str) -> bool:
        phrase = ''.join(filter(str.isalnum,s)).lower()
        return phrase[:] == phrase[::-1]
