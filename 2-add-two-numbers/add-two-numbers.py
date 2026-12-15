# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        
        p1=l1
        p2=l2
        carry=0
        dummy=ListNode()
        tail=dummy
        while p1 or p2 or carry>0:
            n1=p1.val if p1 else 0
            n2=p2.val if p2 else 0
            digit=(n1+n2+carry)%10
            carry=(n1+n2+carry)//10
            new_node=ListNode(digit)
            tail.next=new_node
            tail=new_node
            #step ahead
            if p1:
                p1=p1.next
            else:
                p1=None
            if p2:
                p2=p2.next
            else:
                p2=None
        return dummy.next