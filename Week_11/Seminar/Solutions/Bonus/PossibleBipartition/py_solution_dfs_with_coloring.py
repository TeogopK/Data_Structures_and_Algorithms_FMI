# https://leetcode.com/problems/possible-bipartition/


class Solution:
    # mark every node with color
    # we can use only two colors for separation => red and blue => boolean True/False
    def dfs(self, current, current_color, colors, graph):
        if current in colors:
            return colors[current] == current_color

        colors[current] = current_color

        for neighbor in graph[current]:
            if not self.dfs(neighbor, not current_color, colors, graph):
                return False

        return True

    def possibleBipartition(self, n: int, dislikes: List[List[int]]) -> bool:
        graph = {v: set() for v in range(1, n + 1)}

        for a, b in dislikes:
            graph[a].add(b)
            graph[b].add(a)

        colors = {}

        for vertex in graph:
            if vertex not in colors:
                if not self.dfs(vertex, True, colors, graph):
                    return False

        return True
