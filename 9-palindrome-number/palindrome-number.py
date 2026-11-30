class Solution(object):
    def isPalindrome(self, x):
        pal = str(x)
        return (pal == pal[::-1])
        