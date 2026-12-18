# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # base cases
        if list1 == None and list2 == None:
            return None
        if list1 == None: # add the rest of remaining list
            return list2
        elif list2 == None:
            return list1

        # add one and iter.
        if list1.val < list2.val:
            head = list1
            list1 = list1.next
        else:
            head = list2
            list2 = list2.next
        
        # recur
        head.next = self.mergeTwoLists(list1, list2)
        return head
        
