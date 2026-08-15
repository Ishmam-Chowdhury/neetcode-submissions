class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        mx = 0
        mxfreq = 0
        freq = [0]*26
        l = 0
        for r in range(n):
            freq[ord(s[r]) - ord("A")] += 1
            mxfreq = max(mxfreq, freq[ord(s[r]) - ord("A")])
            window = r-l+1
            replace = window - mxfreq
            if replace > k:
                freq[ord(s[l]) - ord("A")] -=1
                l += 1
            mx = max(mx, r-l+1)
        return mx