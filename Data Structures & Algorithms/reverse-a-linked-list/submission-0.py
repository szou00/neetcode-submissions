# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev_item = None
        current = head
        while current:
            temp = current.next 
            current.next = prev_item
            prev_item = current
            current = temp 
        return prev_item

        # let myself be the next item 
        # temp store next item's next
        # have next item point back to prev
        # let myself be the temp item again 
        # when there's no next item, return current 



        