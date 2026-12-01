"""
LeetCode: 350
Title: Intersection of Two Arrays II
Difficulty: Easy

"""

class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        output = []
        if len(nums1) > len(nums2):
            frequency = len(nums2)
            verifier = nums2
            checker = nums1
        else:
            frequency = len(nums1)
            verifier = nums1
            checker = nums2

        for i in range(frequency):
            if verifier[i] in checker:
                output.append(verifier[i])
                checker.remove(verifier[i])
        
        return output
