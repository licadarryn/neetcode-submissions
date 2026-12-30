# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = tail = ListNode(0)
        carry = 0

        while l1 or l2:
            add = carry

            if l1:
                add += l1.val
                l1 = l1.next
            if l2:
                add += l2.val
                l2 = l2.next

         
            digit = add % 10
            tail.next = ListNode(digit)
            carry = add // 10
            tail = tail.next
        
        if carry:
            tail.next = ListNode(carry)

        return dummy.next