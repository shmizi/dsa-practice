#Leetcode 1929. Concatenation of Array
#this one has so many ways to solve it lmao

#multiply the array by 2 to get the concatenation of the array
class Solution(object):
    def getConcatenation(self, nums):
        return nums * 2

#add the array to itself to get the concatenation of the array
class Solution(object):
    def getConcatenation(self, nums):
        return nums + nums

#use a for loop to append the array to itself to get the concatenation of the array
class Solution(object):
    def getConcatenation(self, nums):
        result = []
        for i in range(len(nums)):
            result.append(nums[i])
        for i in range(len(nums)):
            result.append(nums[i])
        return result

#use concatenation of two lists to get the concatenation of the array
class Solution(object):
    def getConcatenation(self, nums):
        return [*nums, *nums]
    