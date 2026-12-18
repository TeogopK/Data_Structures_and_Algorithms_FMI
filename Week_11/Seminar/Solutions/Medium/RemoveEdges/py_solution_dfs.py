# https://www.hackerrank.com/contests/sda-test5-2022-2023-43wdst52/challenges/challenge-1761/problem

"""Solution using DFS with recursion - a subtree with even size is cut off."""

import sys

sys.setrecursionlimit(int(1e5))


def dfs(current, visited, graph, cuts):
    visited.add(current)

    children = 1
    for neighbor in graph[current]:
        if neighbor not in visited:
            children += dfs(neighbor, visited, graph, cuts)

    if children % 2 == 0:
        cuts.append(current)
        return 0

    return children


N, M = map(int, input().split())
graph = {v: set() for v in range(1, N + 1)}

for _ in range(M):
    x, y = map(int, input().split())

    graph[x].add(y)
    graph[y].add(x)

cuts = []
dfs(1, set(), graph, cuts)

# the whole tree (the root) is not an edge
print(len(cuts) - 1)
