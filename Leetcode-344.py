#Leetcode 344. Reverse String

#either use two pointer approach or use python built in function to reverse the string, which i didn't
#or use slicing to reverse the string, which i did


class Solution(object):
    def reverseString(self, s):
        s[:] = s[::-1]
        return s

#or use s.reverse() method to reverse the string
class Solution(object):
    def reverseString(self, s):
        return s.reverse()