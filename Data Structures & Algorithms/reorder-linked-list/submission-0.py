# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow, fast = head, head
        # split list into two
        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
        
        # reverse second half
        second = slow.next
        prev = slow.next = None

        # store prev. to reverse order while traversing forward
        while second:
            temp = second.next # remember node in front
            second.next = prev # reverse order to prev node
            prev = second # reset prev to curr
            second = temp # head is now the remembered node at the front
        # prev is now new head of reversed list

        # merge the two halfs
        first, second = head, prev
        while second: # second half is shorter
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2


