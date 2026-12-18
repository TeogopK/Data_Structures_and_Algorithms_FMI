# https://leetcode.com/problems/find-the-town-judge/


class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        N = n + 1
        trusted_by = [0] * N
        trusts_in = [0] * N

        for a, b in trust:
            trusted_by[b] += 1
            trusts_in[a] += 1

        for i in range(1, N):
            if trusts_in[i] == 0 and trusted_by[i] == n - 1:
                return i

        return -1
