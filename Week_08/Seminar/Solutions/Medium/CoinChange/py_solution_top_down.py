# https://leetcode.com/problems/coin-change/

INF = int(1e12)


def coins_dyn(coins, amount, memo):
    if amount < 0:
        return INF
    if amount == 0:
        return 0
    if amount in memo:
        return memo[amount]

    ans = [coins_dyn(coins, amount - x, memo) for x in coins]

    memo[amount] = min(ans) + 1
    return memo[amount]


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        ans = coins_dyn(coins, amount, {})
        return ans if ans < INF else -1
