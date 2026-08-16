class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x<0:
            return False
        x = str(x)
        st = x[::-1]
        if st == x:
            return True
        return False