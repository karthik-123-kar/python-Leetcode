class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class MyLinkedList(object):

    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0        

    def get(self, index):
        """
        :type index: int
        :rtype: int
        """
        if not self.head:
            return -1
        if index<0 or index >=self.size:
            return -1
        curr=self.head
        for i in range (index):
            curr=curr.next
        return curr.data

    def addAtHead(self, val):
        """
        :type val: int
        :rtype: None
        """
        new_node = Node(val) #Create new node
        if not self.head:
            self.head=new_node
            self.tail=new_node
        else:
            new_node.next=self.head
            self.head=new_node
        self.size+=1
    def addAtTail(self, val):
        """
        :type val: int
        :rtype: None
        """
        if self.size==0:
            self.addAtHead(val)
        else:
            new_node=Node(val)
            self.tail.next=new_node
            self.tail=new_node
            self.size+=1

    def addAtIndex(self, index, val):
        """
        :type index: int
        :type val: int
        :rtype: None
        """
        if index<=0:
            self.addAtHead(val)
        elif index==self.size:
            self.addAtTail(val)
        elif 0<index<self.size:
            new_node=Node(val)
            curr=self.head
            for i in range(index-1):
                curr=curr.next
            new_node.next=curr.next
            curr.next=new_node
            self.size+=1
        else:
            pass
    def deleteAtIndex(self, index):
        """
        :type index: int
        :rtype: None
        """
        if index==0 and self.size !=0:
            self.head=self.head.next
            self.size-=1
        elif index==self.size-1:
            curr=self.head
            while curr.next.next != None:
                curr=curr.next
            curr.next=None
            self.tail=curr
            self.size-=1
        elif 0<index<self.size-1:
            curr=self.head
            for i in range(index-1):
                curr=curr.next
            curr.next=curr.next.next
            self.size-=1


# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)