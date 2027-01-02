# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# s = start of list
# n-1 = end of list 
# as u traverse along beginning of list, set s = n - 1

# odd:  [1... m .... n-1], m_i = n/2
# even: [1... m1 m2 .... n-1], m_1 = n/2 - 1 and n/2
# everything from midpoint onwards could be reversed
# and then zipper merge beginning to the end
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head.next

        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next
        
        # slow should be the midpoint 
        curr = slow.next
        slow.next = None
        prev = None
        while curr != None:
            temp = curr.next
            curr.next = prev 
            prev = curr 
            curr = temp
        
        # prev will be the midpoint now?
        pointer = head
        while prev != None:
            temp1 = pointer.next
            temp2 = prev.next
            pointer.next = prev
            prev.next = temp1
            pointer = temp1
            prev = temp2
