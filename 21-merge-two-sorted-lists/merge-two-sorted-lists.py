class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy=ListNode()
        tail=dummy
        p1=list1
        p2=list2
        while p1 and p2:
            if p1.val<=p2.val:
                tail.next=p1
                tail=p1
                p1=p1.next
            else:
                tail.next=p2
                tail=p2
                p2=p2.next
        while p1:
            tail.next=p1
            tail=p1
            p1=p1.next
        while p2:
            tail.next=p2
            tail=p2
            p2=p2.next
        return dummy.next