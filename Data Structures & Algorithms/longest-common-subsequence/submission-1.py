from functools import cache
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        @cache
        def _longestCommonSubsequence(i, j):
            if i == m or j == n:
                return 0
            if text1[i] == text2[j]:
                return 1 + _longestCommonSubsequence(i + 1, j + 1)
            else:
                return max(_longestCommonSubsequence(i, j + 1), _longestCommonSubsequence(i + 1, j))
            return
        return _longestCommonSubsequence(0, 0)