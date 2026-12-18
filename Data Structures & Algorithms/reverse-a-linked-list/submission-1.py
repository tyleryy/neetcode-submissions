# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def recur(self, head):
        
        # edge case if empty
        if head == None: 
            return None, None
        # stop at last node
        if head.next == None:
            return head, head
        
        # reversing the next connection
        prev, first = self.recur(head.next)
        head.next = None
        prev.next = head

        # return tail as new head
        # return head as tail of new list
        return head, first

    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        return self.recur(head)[1]
        
        