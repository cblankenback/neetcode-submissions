# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        prev = None
        first_pass = False
        while curr:
            temp_curr = curr
            for i in range(k):
                if not temp_curr:
                    return head
                temp_curr = temp_curr.next
            prev_start = curr
            for i in range(k):
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            
            prev_start.next = curr
            if first_pass == False:
                head = prev
                first_pass = True
            else:
                old_curr.next = prev
            prev = prev_start
            old_curr = prev
        return head


