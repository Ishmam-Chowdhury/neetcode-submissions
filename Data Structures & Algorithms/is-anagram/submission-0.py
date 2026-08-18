class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # s = s.replace(" ", "")
        # t = t.replace(" ", "")
        # s = Counter(s)
        # t = Counter(t)
        # if s == t:
        #     return True
        # return False
        return Counter(s) == Counter(t)