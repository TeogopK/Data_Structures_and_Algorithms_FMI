# https://leetcode.com/problems/house-robber/


class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        answers = [-1] * n

        for i, num in enumerate(nums):
            if i == 0:
                answers[i] = num
            elif i == 1:
                answers[i] = max(answers[0], num)
            else:
                answers[i] = max(answers[i - 2] + num, answers[i - 1])

        return answers[n - 1]
