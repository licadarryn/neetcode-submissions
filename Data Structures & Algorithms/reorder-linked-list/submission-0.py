# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        slow = fast = head

        while fast and fast.next: 
            slow = slow.next
            fast = fast.next.next

        sec = slow

        prev, cur = None, sec
        while cur:
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt

        sec = prev

        while sec.next: 
            save1 = head.next
            save2 = sec.next

            head.next = sec 
            sec.next = save1 

            head = save1 
            sec = save2 