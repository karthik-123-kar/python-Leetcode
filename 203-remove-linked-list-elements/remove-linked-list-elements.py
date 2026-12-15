class Solution:
    def removeElements(self, head, val):

        # Remove elements from beginning
        while head and head.val == val:
            head = head.next

        # Start checking remaining nodes
        temp = head

        while temp and temp.next:

            if temp.next.val == val:
                temp.next = temp.next.next

            else:
                temp = temp.next

        return head