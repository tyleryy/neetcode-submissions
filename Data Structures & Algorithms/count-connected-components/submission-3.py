class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
        1. Iterate through edges
        2. Check parents
        3. If different, union them and subtract -1 from the total nodes
        4. remaining is the number of connected components

        Note the connected components are represented as "shallow" trees
        - one parent (since equal parent is how we determine if part of same component)
        - one level with all other children

        - However, this breaks when we union two larger components together (more than 2 levels)
        - which is why we need path compression
        """

        rank = [1 for _ in range(n)] # num of connected nodes (children)
        parent = [i for i in range(n)] # parent of ith node

        def find(n1):
            # find parent of n1 node
            while n1 != parent[n1]:
                parent[n1] = parent[parent[n1]] # case where parent is in the shallow level
                n1 = parent[n1]
            return parent[n1]
        
        def union(n1, n2):
            p_n1 = find(n1)
            p_n2 = find(n2)

            if p_n1 == p_n2:
                return 0
            else:
                if rank[p_n1] > rank[p_n2]:
                    parent[p_n2] = p_n1
                    rank[p_n1] += rank[p_n2]
                else:
                    parent[p_n1] = p_n2
                    rank[p_n2] += rank[p_n1]
                return 1
        
        for u, v in edges:
            n -= union(u, v)
        return n
 
        

