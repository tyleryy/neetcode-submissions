# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        """
        Intuition: BFS and encode the level then place in level-order list accordingly
        """
        
        if not root:
            return []

        # BFS
        queue = [(root,0)]
        order = []

        while queue:

            curr = queue.pop(0)

            # level placement logic
            if curr[1] + 1 > len(order):
                order.append([curr[0].val])
            else:
                order[-1].append(curr[0].val)

            if curr[0].left:
                queue.append((curr[0].left,curr[1] + 1))
            if curr[0].right:
                queue.append((curr[0].right,curr[1] + 1))

        return order
    