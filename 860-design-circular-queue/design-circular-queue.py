class MyCircularQueue(object):

    def __init__(self, k):
        """
        :type k: int
        """
        self.q=[0]*k
        self.k=k
        #head=first position
        #tail=last position=last element
        self.head=0
        self.size=0


    def enQueue(self, value):
        """
        :type value: int
        :rtype: bool
        """
        if self.size==self.k:
            #q is full
            return False       
        tail=(self.head+self.size)%self.k
        self.q[tail]=value
        self.size+=1
        return True

    def deQueue(self):
        """
        :rtype: bool
        """
        if self.size==0:
            return False
        self.head=(self.head+1) % (self.k)
        self.size-=1
        return True

    def Front(self):
        """
        :rtype: int
        """
        if self.size==0:
            return -1
        else:
            return self.q[self.head]

    def Rear(self):
        """
        :rtype: int
        """
        if self.size==0:
            return -1
        tail=(self.head+self.size-1)%self.k   
        return self.q[tail]

    def isEmpty(self):
        
        return self.size==0

    def isFull(self):
        """
        :rtype: bool
        """
        return self.size==self.k


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()