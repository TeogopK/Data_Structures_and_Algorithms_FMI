# https://leetcode.com/problems/longest-increasing-subsequence/


class Solution:
    def lengthOfLIS(self, nums) -> int:
        dp = [1 for _ in nums]
        for i in range(len(nums)):
            # For each i we find the length of the LIS that ends with nums[i].
            # The base case is 1 - each number is a subsequence of length 1.
            for j in range(i):
                if nums[j] < nums[i]:
                    # If a number before nums[i] is lower than nums[i], then we can
                    # make a longer increasing subsequence by 1 over the one we can make
                    # ending with nums[j]
                    dp[i] = max(dp[i], dp[j] + 1)

        return max(dp)
