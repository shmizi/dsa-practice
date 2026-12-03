#Leetcode 1480. Running Sum of 1d Array

#approach: iterate through the array and keep adding the current element to a variable and append that variable to the output array.

class Solution(object):
    def runningSum(self, nums):
        outp = []
        a = 0
        for i in range(len(nums)):
            a += nums[i]
            outp.append(a)
        return outp