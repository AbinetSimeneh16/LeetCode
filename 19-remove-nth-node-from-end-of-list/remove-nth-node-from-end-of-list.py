# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        dummy = ListNode(0)
        dummy.next = head

        current = head
        size = 0

        while current:
            size += 1
            current = current.next

        current = dummy

        for i in range(size - n):
            current = current.next

        current.next = current.next.next

        return dummy.next
        