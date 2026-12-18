# https://leetcode.com/problems/all-paths-from-source-to-target/


class Solution:
    def dfs(self, current_node, end_node, path, visited, all_paths, graph):
        for neighbor in graph[current_node]:
            if neighbor in visited:
                continue

            if neighbor == end_node:
                all_paths.append(path + [end_node])
                continue

            path.append(neighbor)
            visited.add(neighbor)

            self.dfs(neighbor, end_node, path, visited, all_paths, graph)

            path.pop()
            visited.remove(neighbor)

        return all_paths

    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        N = len(graph)

        start_node = 0
        end_node = N - 1

        all_paths = []
        path = [start_node]
        visited = set([start_node])

        return self.dfs(start_node, end_node, path, visited, all_paths, graph)
