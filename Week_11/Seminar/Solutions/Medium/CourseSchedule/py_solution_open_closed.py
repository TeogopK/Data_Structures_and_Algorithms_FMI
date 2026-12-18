# https://leetcode.com/problems/course-schedule/


class Solution:
    # o - opened
    # c - closed
    # u - unopened
    def dfs(self, current, visited, graph):
        if visited[current] == "c":
            return True

        if visited[current] == "o":
            return False

        visited[current] = "o"

        for neighbor in graph[current]:
            if not self.dfs(neighbor, visited, graph):
                return False

        visited[current] = "c"

        return True

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = {v: set() for v in range(numCourses)}
        visited = ["u"] * numCourses

        for course, prerequisite in prerequisites:
            graph[course].add(prerequisite)

        for vertex in range(numCourses):
            if visited[vertex] == "u":
                if not self.dfs(vertex, visited, graph):
                    return False

        return True
