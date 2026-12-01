# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        
        while len(lists) > 1:
            new_list = []
            for i in range(0, len(lists), 2):
                l1 = lists[i] if i < len(lists) else None
                l2 = lists[i + 1] if i + 1 < len(lists) else None
                dummy = ListNode()
                curr = dummy
                while l1 and l2:
                    if l1.val > l2.val:
                        curr.next = l2
                        l2 = l2.next
                    else:
                        curr.next = l1
                        l1 = l1.next
                    curr = curr.next
                
                if not l1:
                    curr.next = l2
                elif not l2:
                    curr.next = l1
                new_list.append(dummy.next)
            lists = new_list
        return lists[0]

        