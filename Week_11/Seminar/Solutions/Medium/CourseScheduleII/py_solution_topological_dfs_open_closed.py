# https://leetcode.com/problems/course-schedule-ii/


class Solution:
    # u - unopened
    # o - opened
    # c - closed
    def dfs(self, current, visited, result, graph):
        if visited[current] == "c":
            return True

        if visited[current] == "o":
            return False

        visited[current] = "o"

        for neighbor in graph[current]:
            if not self.dfs(neighbor, visited, result, graph):
                return False

        result.append(current)
        visited[current] = "c"

        return True

    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {v: set() for v in range(numCourses)}
        visited = ["u"] * numCourses

        for course, prerequisite in prerequisites:
            graph[course].add(prerequisite)

        result = []

        for vertex in range(numCourses):
            if visited[vertex] == "u":
                if not self.dfs(vertex, visited, result, graph):
                    return []

        return result
