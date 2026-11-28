# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr = head
        prev = None
        firstpass = False
        while curr:
            check = curr
            for i in range(k):
                if not check:
                    return head
                check = check.next
            inital = curr

            for i in range(k):
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
                
            inital.next = curr
            
            if firstpass == False:
                head = prev
                firstpass = True
            else:
                group_prev.next = prev   # Updates 1.next from 3 -> 4!

            group_prev = inital          # Saves 1 (or 3 on Pass 2) for the NEXT group!
        return head
            