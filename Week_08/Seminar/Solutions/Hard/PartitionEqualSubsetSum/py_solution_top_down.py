# https://leetcode.com/problems/partition-equal-subset-sum/


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = sum(nums)
        if total_sum % 2 != 0:
            return False

        memo = {}

        def eq_sum(index, s):
            if s <= 0 or index == -1:
                return s == 0
            if (index, s) in memo:
                return memo[(index, s)]

            memo[(index, s)] = eq_sum(index - 1, s - nums[index]) or eq_sum(
                index - 1, s
            )
            return memo[(index, s)]

        # is there a subset with sum total_sum / 2?
        return eq_sum(len(nums) - 1, total_sum // 2)
