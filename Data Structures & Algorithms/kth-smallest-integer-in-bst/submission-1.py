# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        """
        Intuition: DFS and have a running counter for when recursive call ends
        If you DFS first choosing left and post order traversal, you will get kth smallest nodes
        in order.
        """

        counter = 0

        def dfs(root):
            nonlocal counter
            
            if root.left:
                res1 = dfs(root.left)
                if res1:
                    return res1

            counter += 1

            if counter == k:
                return root.val

            if root.right:
                res2 = dfs(root.right)
                if res2:
                    return res2
        
        return dfs(root)
        