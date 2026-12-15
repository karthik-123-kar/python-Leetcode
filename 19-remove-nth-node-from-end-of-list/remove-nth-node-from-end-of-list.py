# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val

        
class Solution(object):
    def removeNthFromEnd(self, head, n):


        dummy=ListNode(0,head)
        ahead=dummy
        for i in range(n+1):
            ahead = ahead.next
        behind=dummy
        while ahead:
            ahead=ahead.next
            behind=behind.next
        behind.next=behind.next.next
        return dummy.next