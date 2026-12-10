"""
LeetCode: 3668
Title: Power of Two
Difficulty: Easy

"""

class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n == 1:
            return True
            
        result = 1

        while result < n:
            result = result * 2
            if result == n:
                return True

        else:
            return False
