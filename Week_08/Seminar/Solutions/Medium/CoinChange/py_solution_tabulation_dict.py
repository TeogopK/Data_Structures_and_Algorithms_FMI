# https://leetcode.com/problems/coin-change/


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        INF = float("inf")
        dp = {}
        dp[0] = 0

        for coin in coins:
            dp[coin] = 1

        for i in range(1, amount + 1):
            potential_solution = []

            for coin in coins:
                current_min_for_coin = INF

                if i - coin >= 0 and i - coin in dp:
                    current_min_for_coin = dp[i - coin]
                potential_solution.append(current_min_for_coin)

            dp[i] = min(potential_solution) + 1

        return dp[amount] if dp[amount] != INF else -1
