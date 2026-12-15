class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        def expandAroundCenter(l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            # return l + 1, r #length is r - l
            return l, r
        
        longest = 0
        start, end = 0, 0
        for i in range(n):
            for i0 in (0, 1):
                l, r = expandAroundCenter(i, i + i0)
                # if r - l >= longest:
                if r - l + 1 >= longest:
                    longest = r - l + 1
                    # start, end = l, r
                    start, end = l + 1, r
        return s[start:end]

'''
aa
a
a | a

abac
b aba
a
c

abba
a
b
b
a

abba
a ab
b abba
b ba
a
'''
