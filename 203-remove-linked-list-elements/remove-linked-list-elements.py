# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:

        # Create a dummy node
        dummy = ListNode(0)
        dummy.next = head

        # Initialize pointers
        previous = dummy
        current = head

        # Traverse the linked list
        while current:

            if current.val == val:
                # Skip the current node
                previous.next = current.next
            else:
                # Move previous forward
                previous = current

            # Move current forward
            current = current.next

        return dummy.next

        
        