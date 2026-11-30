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
            temp_curr = curr
            for i in range(k):
                if temp_curr:
                    temp_curr = temp_curr.next
                else:
                    return head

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
                prev_group.next = prev   
            prev_group = inital

        
        return head
