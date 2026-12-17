# Buying
from functools import cache
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        @cache
        def _maxProfit(i, buying):
            if i >= n:
                return 0
            if buying:
                # Buy or skip
                return max(-prices[i] + _maxProfit(i + 1, False), _maxProfit(i + 1, True)
                )
            else:
                # Sell (cooldown) or keep holding
                return max(
                    prices[i] + _maxProfit(i + 2, True), _maxProfit(i + 1, False)
                )
        return _maxProfit(0, True)

        
