# https://leetcode.com/problems/find-if-path-exists-in-graph/

from collections import deque


class Solution:
    def dfs(self, current, destination, visited, graph):
        if current == destination:
            return True

        visited.add(current)

        for neighbor in graph[current]:
            if neighbor not in visited:
                if self.dfs(neighbor, destination, visited, graph):
                    return True

        return False

    def bfs(self, starting_vertex, destination, visited, graph):
        q = deque([starting_vertex])
        visited.add(starting_vertex)

        while q:
            current = q.popleft()

            if current == destination:
                return True

            for neighbor in graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    q.append(neighbor)

        return False

    def validPath(
        self, n: int, edges: List[List[int]], source: int, destination: int
    ) -> bool:
        graph = {v: set() for v in range(n)}

        for x, y in edges:
            graph[x].add(y)
            graph[y].add(x)

        return self.bfs(source, destination, set(), graph)
        # return self.dfs(source, destination, set(), graph)
