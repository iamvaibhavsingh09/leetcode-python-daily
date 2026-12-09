"""
LeetCode: 367
Title: Valid Perfect Square
Difficulty: Easy

"""

class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num == 1:
            return True

        for i in range(1,num):
            square = i * i
            
            if square > num:
                return False
            
            if square == num:
                return True
