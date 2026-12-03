#Leetcode 217. Contains Duplicate

# approach: convert the array to set and if the length of the set is not equal to the length of the array, then there are duplicates in the array.

class Solution(object):
    def containsDuplicate(self, nums):
        return len(set(nums)) != len(nums)
        