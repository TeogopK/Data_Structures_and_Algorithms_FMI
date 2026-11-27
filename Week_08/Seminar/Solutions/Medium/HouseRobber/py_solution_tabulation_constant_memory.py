# https://leetcode.com/problems/house-robber/


class Solution:
    def rob(self, nums: List[int]) -> int:
        prev_two = 0
        prev_one = 0

        for num in nums:
            current = max(prev_one, prev_two + num)

            prev_two = prev_one
            prev_one = current

        return prev_one
