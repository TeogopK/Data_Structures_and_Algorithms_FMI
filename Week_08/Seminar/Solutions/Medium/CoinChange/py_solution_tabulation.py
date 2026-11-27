# https://leetcode.com/problems/coin-change/


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        size = amount + 1
        dp = [float("inf")] * size

        # Base
        dp[0] = 0

        # Solver
        for i in range(1, amount + 1):
            candidates = [
                dp[i - coin] if i - coin >= 0 else float("inf") for coin in coins
            ]
            dp[i] = min(candidates) + 1

        return dp[amount] if dp[amount] != float("inf") else -1
