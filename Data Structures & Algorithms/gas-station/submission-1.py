class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        total_gas = sum(gas)
        total_cost = sum(cost)
        if total_gas < total_cost:
            return -1
        n = len(gas)
        res = 0
        current_gas = 0
        for i, g in enumerate(gas):
            current_gas += g - cost[i]
            if current_gas < 0:
                current_gas = 0
                res = i + 1
        return res
