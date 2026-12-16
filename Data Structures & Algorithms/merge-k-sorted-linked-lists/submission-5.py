# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]
        
        while len(lists) > 1:
            res = []
            for i in range(0, len(lists), 2):
                list1 = lists[i] if i < len(lists) else None
                list2 = lists[i + 1] if i + 1 < len(lists) else None
                dummy = ListNode()
                curr = dummy
                
                while list1 and list2:
                    if list1.val > list2.val:
                        curr.next = list2
                        curr = curr.next
                        list2 = list2.next
                    else:
                        curr.next = list1
                        curr = curr.next
                        list1 = list1.next
                if list2:
                    curr.next = list2
                elif list1:
                    curr.next = list1
                res.append(dummy.next)
            lists = res
        return res[0] 
