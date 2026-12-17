"""
LeetCode: 383
Title: Ransom Note
Difficulty: Easy

"""

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        stock = {}

        for val in magazine:
            if val in stock:
                stock[val] +=  1
            else:
                stock[val] = 1

        for var in ransomNote:
            if var in stock and stock[var] > 0:
                stock[var] -= 1
            else: 
                return False

        return True
