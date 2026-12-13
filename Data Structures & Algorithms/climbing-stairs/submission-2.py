from functools import cache
class Solution:
    def climbStairs(self, n: int) -> int:
        one, two = 1, 1
        for i in range(n - 1):
            one, two = one + two, one
        return one

        # @cache
        # def _climbStairs(i):
        #     if i == n:
        #         return 1
        #     if i > n :
        #         return 0
        #     return _climbStairs(i + 1) + _climbStairs(i + 2)
        # return _climbStairs(0)

