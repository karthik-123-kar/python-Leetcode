class Solution(object):
    def simplifyPath(self, path):
        
        stk=[]
        token= path.split('/')
        for t in token:
            if t =='' or t=='.':
                continue
            elif t == '..':
                if stk:
                    stk.pop()
            else:
                stk.append(t)
        return "/"+"/".join(stk)