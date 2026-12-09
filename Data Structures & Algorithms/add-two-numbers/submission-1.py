class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        tail = dummy

        curr1 = l1
        curr2 = l2
        carry = 0

        while curr1 is not None or curr2 is not None or carry:
            val1 = curr1.val if curr1 else 0
            val2 = curr2.val if curr2 else 0

            # Calculate the digit and carry
            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10

            # Create and connect the new node
            tail.next = ListNode(digit)
            tail = tail.next

            # Move both pointers
            curr1 = curr1.next if curr1 else None
            curr2 = curr2.next if curr2 else None

        return dummy.next