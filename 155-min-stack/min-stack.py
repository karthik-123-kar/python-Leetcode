class MinStack(object):

    def __init__(self):
      self.stk=[]  

    def push(self, value):
        
        if not self.stk:
            self.stk.append((value, value))
        else:
            current_min = min(value, self.stk[-1][1])
            self.stk.append((value, current_min))
        

    def pop(self):
       
        self.stk.pop()

    def top(self):
       
        return self.stk[-1][0]
        

    def getMin(self):
        
        return self.stk[-1][1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()