class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        def expand_around_center(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return (l + 1, r) # size is r - (l + 1)
        longest = 0
        start, end = 0, 0
        for i in range(n):
            for i0 in (0, 1):
                l, r = expand_around_center(i, i + i0)
                if r - l > longest:
                    longest = r - l
                    start, end = l, r
        return s[start:end]
        
        
        