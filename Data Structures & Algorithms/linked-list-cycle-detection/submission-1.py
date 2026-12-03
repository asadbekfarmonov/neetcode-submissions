# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        curr = head
        left = head
        right = head

        while right is not None and right.next is not None:
            left = left.next
            right = right.next.next

            if left == right:
                return True
            
            
        return False