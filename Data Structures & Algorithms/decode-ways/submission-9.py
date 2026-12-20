'''
At each digit, how many ways can I decode the string up to this point?
'''
from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:
        '''
        Bottom-up optimised
        '''
        # n = len(s)
        # prev2 = 0
        # prev1 = 1
        # for i in range(n - 1, - 1, - 1):
        #     curr = 0
        #     if s[i] == '0':
        #         curr = 0
        #         prev2, prev1 = prev1, curr
        #         continue
        #     curr = prev1
        #     if i + 1 < n and 10 <= int(s[i:i+2]) <= 26:
        #         curr += prev2
        #     prev2, prev1 = prev1, curr
        # return prev1

        '''
        Bottom-up
        '''
        n = len(s)
        dp = [0] * (n + 1)
        dp[n] = 1
        for i in range(n - 1, - 1, - 1):
            if s[i] == '0':
                dp[i] = 0
                continue
            dp[i] += dp[i + 1]
            if 10 <= int(s[i:i+2]) <= 26:
                dp[i] += dp[i + 2]
        return dp[0]

        '''
        Top down
        '''
        # n = len(s)
        # @cache
        # def dfs(i):
        #     if i == n:
        #         return 1
        #     if s[i] == '0':
        #         return 0
        #     ways = dfs(i + 1)
        #     if i + 1 < n and 10 <= int(s[i:i+2]) <= 26:
        #         ways += dfs(i + 2)
        #     return ways
        # return dfs(0)
        