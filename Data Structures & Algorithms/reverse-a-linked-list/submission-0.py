# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def recur(self, head):
        if head == None: 
            return None, None
        if head.next == None:
            return head, head
        prev, first = self.recur(head.next)
        head.next = None
        prev.next = head

        return head, first

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        return self.recur(head)[1]
        
        