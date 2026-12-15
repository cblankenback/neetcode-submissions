# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        prev = None
        prev_end = None
        while curr:
            tempcurr = curr
            for i in range(k):
                if not tempcurr:
                    return head
                tempcurr = tempcurr.next
            start = curr
            for i in range(k):
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            start.next = curr
            if prev_end:
                prev_end.next = prev
            else:
                head = prev
            prev_end = start




        return head

            
