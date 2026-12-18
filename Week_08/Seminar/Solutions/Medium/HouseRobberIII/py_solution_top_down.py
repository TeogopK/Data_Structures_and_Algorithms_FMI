# https://leetcode.com/problems/house-robber-iii/


class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        memo = {}

        def dfs(curr):
            if not curr:
                return 0
            if curr in memo:
                return memo[curr]

            with_curr = curr.val
            if curr.left:
                with_curr += dfs(curr.left.left) + dfs(curr.left.right)
            if curr.right:
                with_curr += dfs(curr.right.left) + dfs(curr.right.right)

            without_curr = dfs(curr.left) + dfs(curr.right)
            memo[curr] = max(with_curr, without_curr)
            return memo[curr]

        return dfs(root)
