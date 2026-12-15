# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution(object):
    def swapPairs(self, head):
        
        dummy = ListNode(0, head)
        prev = dummy

        while prev.next and prev.next.next:
            first = prev.next
            second = first.next

            # Swap first and second
            prev.next = second
            first.next = second.next
            second.next = first

            # Move prev to the end of the swapped pair
            prev = first

        return dummy.next