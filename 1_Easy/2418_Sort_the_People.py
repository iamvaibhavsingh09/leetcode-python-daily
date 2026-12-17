"""
LeetCode: 2418
Title: Sort the People
Difficulty: Easy

"""

class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
            def myfunc(e):
                return e[1]
            
            newList =[]
            
            for index, var in enumerate(names):
                newList.append((var,heights[index]))

            newList.sort(reverse=True, key= myfunc)
            finalList = []

            for name,height in newList:
                finalList.append(name)

            return finalList
