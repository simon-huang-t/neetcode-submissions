from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # @cache
        # def _uniquePaths(i, j):
        #     if i == m - 1 and j == n - 1:
        #         return 1
        #     if i >= m or j >= n:
        #         return 0
        #     return _uniquePaths(i + 1, j) + _uniquePaths(i, j + 1)
        # return _uniquePaths(0, 0)

        '''
        '''
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        # dp[m][n] = 1
        for i in range(m - 1, - 1, - 1):
            for j in range(n - 1, - 1, - 1):
                if i == m - 1 and j == n - 1:
                    dp[i][j] = 1
                else:
                    dp[i][j] = dp[i + 1][j] + dp[i][j + 1]
        return dp[0][0]

        '''
        Not working
        '''
        # prev_row = [0] * (n + 1)
        # prev_row[n] = 1
        # for i in range(m - 1, - 1, - 1):
        #     cur_row = [0] * (n + 1)
        #     for j in range(n - 1, - 1, - 1):
        #         cur_row[j] = prev_row[j] + cur_row[j + 1]
        #     prev_row = cur_row
        # return prev_row[0]

        # prev_row = [0] * (n + 1)
        # for i in range(m - 1, -1, -1):
        #     cur_row = [0] * (n + 1)
        #     cur_row[n - 1] = 1 if i == m - 1 else prev_row[n - 1]
        #     for j in range(n - 1, -1, -1):
        #         if i == m - 1 and j == n - 1:
        #             cur_row[j] = 1
        #         else:
        #             cur_row[j] = prev_row[j] + cur_row[j + 1]
        #     prev_row = cur_row
        # return prev_row[0]

        