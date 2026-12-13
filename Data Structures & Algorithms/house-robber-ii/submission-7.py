class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        def rob_linear(start, end):
            prev_prev, prev = nums[start], max(nums[start], nums[start + 1])
            for i in range(start + 2, end):
                prev_prev, prev = prev, max(prev, prev_prev + nums[i])
            return prev
        return max(rob_linear(0, n - 1), rob_linear(1, n))