class Solution:
    def evalRPN(self, tokens):
        
        stk=[]
        ops={'+':lambda a,b : a+b,
        '-':lambda a,b : a-b,
        '*':lambda a,b : a*b,
        '/':lambda a,b : int(float(a)/b)}
        for t in tokens:
            if t in ops:
                b=stk.pop()
                a=stk.pop()
                stk.append(ops[t](a,b))
            else:
                stk.append(int(t))
        return stk[-1]





        # stack = []
        # for x in tokens:
        #     if x in ["+", "-", "*", "/"]:
        #         b = stack.pop()
        #         a = stack.pop()
        #         if x == "+":
        #             stack.append(a + b)
        #         elif x == "-":
        #             stack.append(a - b)
        #         elif x == "*":
        #             stack.append(a * b)
        #         elif x == "/":
        #             stack.append(int(a / b))
        #     else:
        #         stack.append(int(x))
        # return stack[-1]