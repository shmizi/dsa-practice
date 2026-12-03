#Leetcode 125. Valid Palindrome

#approach: two pointer approach, 
# one pointer at the start and one at the end, 
# move inward and check if the characters are equal, 
# if not return false, if yes move both pointers inward and continue checking until the pointers meet or cross each other.

class Solution(object):
    def isPalindrome(self, s):
        l=0
        r = len(s) - 1
        while l < r:
            if not s[l].isalnum():
                l += 1                      # skip junk on the left
            elif not s[r].isalnum():
                r -= 1                      # skip junk on the right
            elif s[l].lower() != s[r].lower():
                return False                # mismatch, not a palindrome
            else:
                l += 1                      # match, move both inward
                r -= 1
        return True

#or a different approach is trim the gaps, commas, and other junk characters from the string, convert it to lower case, and then check if the string is equal to its reverse.

class Solution:
    def isPalindrome(self, s):
        
        s = ''.join(c.lower() for c in s if c.isalnum())
        return s == s[::-1]