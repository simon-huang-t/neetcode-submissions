class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        def expandAroundCenter(l, r):
            count = 0
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
                count += 1
            return count
        
        total = 0
        for i in range(n):
            for i0 in (0, 1):
                total += expandAroundCenter(i, i + i0)

        return total