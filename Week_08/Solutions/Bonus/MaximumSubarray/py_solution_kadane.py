# https://leetcode.com/problems/maximum-subarray/


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        local_max = 0
        global_max = float("-inf")
        for num in nums:
            local_max = max(num, num + local_max)
            global_max = max(global_max, local_max)

        return global_max
