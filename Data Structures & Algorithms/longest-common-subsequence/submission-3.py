from functools import cache
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # m, n = len(text1), len(text2)
        # @cache
        # def _longestCommonSubsequence(i, j):
        #     if i == m or j == n:
        #         return 0
        #     longest = 0
        #     if text1[i] == text2[j]:
        #         longest = 1 + _longestCommonSubsequence(i + 1, j + 1)
        #     else:
        #         longest = max(_longestCommonSubsequence(i + 1, j), _longestCommonSubsequence(i, j + 1))
        #     return longest
            
        # return _longestCommonSubsequence(0, 0)

        ''''''
        m, n = len(text1), len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m - 1, - 1, - 1):
            for j in range(n - 1, - 1, - 1):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])
        return dp[0][0]
