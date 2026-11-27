# https://leetcode.com/problems/minimum-path-sum/


class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        M, N = len(grid), len(grid[0])  # M - rows, N - columns
        dp = [[0] * N for _ in range(M)]

        # BASE
        dp[0][0] = grid[0][0]
        for i in range(1, N):
            dp[0][i] = dp[0][i - 1] + grid[0][i]
        for i in range(1, M):
            dp[i][0] = dp[i - 1][0] + grid[i][0]

        for i in range(1, M):
            for j in range(1, N):
                dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])

        return dp[M - 1][N - 1]
