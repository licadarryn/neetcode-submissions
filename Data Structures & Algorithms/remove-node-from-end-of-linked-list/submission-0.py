# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # index number = total of node - n 
        total = 0

        cur = head
        while cur:
            cur = cur.next
            total += 1

        index = total - n
        track = 0

        prev, cur = None,  head
        while cur: 
            if track == index:
                if index == 0:
                    return head.next
                prev.next = prev.next.next
                break
            prev = cur
            cur = cur.next
            track += 1

        return head 