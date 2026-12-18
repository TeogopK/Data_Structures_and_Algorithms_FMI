# https://leetcode.com/problems/course-schedule-ii/

from collections import deque


class Solution:
    def topological_bfs(self, graph):
        in_degree = {v: 0 for v in graph}

        for vertex in graph:
            for neighbor in graph[vertex]:
                in_degree[neighbor] += 1

        order = []
        q = deque(v for v in graph if in_degree[v] == 0)

        while q:
            current = q.popleft()
            order.append(current)

            for neighbor in graph[current]:
                in_degree[neighbor] -= 1

                if in_degree[neighbor] == 0:
                    q.append(neighbor)

        return order

    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {v: set() for v in range(numCourses)}

        for course, prerequisite in prerequisites:
            graph[prerequisite].add(course)

        order = self.topological_bfs(graph)

        return order if len(order) == numCourses else []
