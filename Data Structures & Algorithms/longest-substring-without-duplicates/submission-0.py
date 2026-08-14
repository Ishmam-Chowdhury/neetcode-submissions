class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        mx = 0
        seen = set()
        n  = len(s)
        for i in range(n):
            while s[i] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[i])
            mx = max(mx, i-left +1)
        return mx