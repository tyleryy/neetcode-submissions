# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)

        def recur(reader):
            if reader == None:
                return 0
            
            level = recur(reader.next) + 1
            if level == n + 1: # one before remove the nth node
                reader.next = reader.next.next
                
            return level
        
        recur(dummy)
        
        return dummy.next
            
            