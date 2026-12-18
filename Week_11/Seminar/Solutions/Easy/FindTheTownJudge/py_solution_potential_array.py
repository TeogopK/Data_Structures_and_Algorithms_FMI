# https://leetcode.com/problems/find-the-town-judge/


class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        N = n + 1
        potential = [0] * N

        for a, b in trust:
            potential[a] -= 1
            potential[b] += 1

        for i in range(1, N):
            if potential[i] == n - 1:
                return i

        return -1
