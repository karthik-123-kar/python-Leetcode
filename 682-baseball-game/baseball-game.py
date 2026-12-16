class Solution(object):
    def calPoints(self, operations):
        
        stk=[]
        for op in operations:
            if op.isdigit():
                stk.append(int(op))
            elif len(op)>1:
                stk.append(-1*(int(op[1:])))
            elif op =='+':
                x=stk[-1]+stk[-2]
                stk.append(x)
            elif op == 'D':
                x=stk[-1]*2
                stk.append(x)
            elif op == 'C':
                stk.pop()
        return sum(stk)