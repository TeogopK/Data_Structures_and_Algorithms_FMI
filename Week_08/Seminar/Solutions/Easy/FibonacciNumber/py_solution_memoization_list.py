# https://leetcode.com/problems/fibonacci-number/


class Solution:
    def _fib(self, n, results):
        if results[n] != -1:
            return results[n]

        Q = self._fib(n - 1, results) + self._fib(n - 2, results)
        results[n] = Q
        return Q

    def fib(self, n: int) -> int:
        results = [-1] * max((n + 1), 2)

        results[0], results[1] = 0, 1
        return self._fib(n, results)
