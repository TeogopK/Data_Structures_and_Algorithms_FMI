# https://leetcode.com/problems/number-of-provinces/


class Solution:
    def dfs(self, current, visited, is_connected):
        visited.add(current)

        for neighbor in range(len(is_connected)):
            if is_connected[current][neighbor] and neighbor not in visited:
                self.dfs(neighbor, visited, is_connected)

    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        N = len(isConnected)
        count = 0
        visited = set()

        for vertex in range(N):
            if vertex in visited:
                continue

            self.dfs(vertex, visited, isConnected)
            count += 1

        return count
