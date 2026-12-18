"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        nodes = {}

        def dfs(curr):
            if curr == None:
                return
            if curr.val in nodes: # end cond. and then backtrack
                return nodes[curr.val]

            newNode = Node(curr.val)
            nodes[curr.val] = newNode # add the new copy to list of nodes

            
            for n in curr.neighbors:
                if n.val in nodes:
                    newNode.neighbors.append(nodes[n.val])
                    # if already visited, we want its reference not a new copy
                else:
                    newNode.neighbors.append(dfs(n)) # else dfs to new node

            return newNode
        
        return dfs(node)