class Solution:
    def isHappy(self, n: int) -> bool:
        def next_number(num):
            next_num = 0
            while num:
                num, remainder = divmod(num, 10)
                next_num += remainder * remainder
            return next_num
        slow, fast = next_number(n), next_number(next_number(n))
        while slow != fast:
            slow = next_number(slow)
            fast = next_number(next_number(fast))
        return slow == 1