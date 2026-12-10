from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:   
        '''
        Bottom-optimised
        '''
        dp = [0] * (n + 1)
        dp[n - 1] = 1
        for i in range(m - 1, - 1, - 1):
            cur_dp = [0] * (n + 1)
            for j in range(n - 1, - 1, - 1):
                if i == m - 1 and j == n - 1:
                    cur_dp[j] = 1
                else:
                    cur_dp[j] = dp[j] + cur_dp[j + 1]
            dp = cur_dp
        return dp[0]

        '''
        '''
        # dp = [[0] * (n + 1) for _ in range(m + 1)]
        # dp[m - 1][n - 1] = 1
        # for i in range(m - 1, - 1, - 1):
        #     for j in range(n - 1, - 1, - 1):
        #         if i == m - 1 and j == n - 1:
        #             dp[i][j] = 1
        #         else:
        #             dp[i][j] = dp[i + 1][j] + dp[i][j + 1]
        # return dp[0][0]

        '''
        '''
        # @cache
        # def _uniquePaths(i, j):
        #     if i == m - 1 and j == n - 1:
        #         return 1
        #     if i == m or j == n:
        #         return  0
        #     return _uniquePaths(i + 1, j) + _uniquePaths(i, j + 1)

        # return _uniquePaths(0, 0)

        

        