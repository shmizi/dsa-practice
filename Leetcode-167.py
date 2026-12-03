#leetcode 167. Two Sum II - Input array is sorted

#two-sum when the array is sorted
# approach: two pointer approach, 
# check the sum of the two numbers at the left and right pointers, 
# if the sum is equal to the target, return the indices, 
# if the sum is less than the target, move the left pointer to the right, 
# if the sum is greater than the target, move the right pointer to the left

class Solution(object):
    
    def twoSum(self, numbers, target):
        l = 0
        r = len(numbers)-1
        while l < r:
            if numbers[l] + numbers[r] == target:
                return [l+1, r+1]
            elif numbers[l]+numbers[r] > target:
                r -=1
            else: 
                l +=1
            
        return []

#the bad solution was a complexity of O(n^2) because it was using a nested loop to check all pairs of numbers,

class Solution(object):
    def twoSum(self, numbers, target):
        for i in range(len(numbers)):
            for j in range(i+1, len(numbers)):
                if numbers[i] + numbers[j] == target:
                    return [i+1, j+1]
        return []
        

#the good solution is a complexity of O(n) because it is using a two pointer approach 
    