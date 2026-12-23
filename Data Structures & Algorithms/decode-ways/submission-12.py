from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:
        n = len(s)
        @cache
        def _numDecodings(i):
            if i == n:
                return 1
            if s[i] == '0':
                return 0
            ways = _numDecodings(i + 1)
            if i + 2 <= n and 10 <= int(s[i:i+2]) <= 26:
                ways += _numDecodings(i + 2)
            return ways

        return _numDecodings(0)
        