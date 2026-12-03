#Leetcode 242. Valid Anagram

#approach: just use sorted() and compare the two strings
class Solution(object):
    def isAnagram(self, s, t):
        return sorted(t)==sorted(s)
        