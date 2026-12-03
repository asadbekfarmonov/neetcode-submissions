class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None:
            return

        # 1. Find the middle
        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Split the linked list
        second = slow.next
        slow.next = None

        # 3. Reverse the second half
        prev = None
        curr = second

        while curr is not None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        # 4. Merge the two halves
        first = head
        second = prev

        while second is not None:
            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2