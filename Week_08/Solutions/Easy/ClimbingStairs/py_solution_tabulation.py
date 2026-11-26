# https://leetcode.com/problems/climbing-stairs/

class Solution:
    def climbStairs(self, n: int) -> int:
        # dp[i] - the number of ways to reach stair i.
        # Stairs 0 and 1 can be reached in exactly one way.
        dp = [1, 1]
        
        for i in range(2, n + 1):
            # Stair i can be reached from stair (i - 1) or from stair (i - 2)
            dp.append(dp[i - 1] + dp[i - 2])

        return dp[n]
