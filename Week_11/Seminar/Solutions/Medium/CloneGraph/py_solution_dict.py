# https://leetcode.com/problems/clone-graph/

"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""


class Solution:
    # cloned: old node -> its copy (the node object is hashable)
    def dfs(self, current, cloned):
        if current in cloned:
            return cloned[current]

        new_node = Node(current.val)
        cloned[current] = new_node

        for neighbor in current.neighbors:
            new_node.neighbors.append(self.dfs(neighbor, cloned))

        return new_node

    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        if not node:
            return node

        return self.dfs(node, {})
