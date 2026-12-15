class Solution(object):
    def generateParenthesis(self, n):

        res=[]
        path=[]
        def backtrack(cnt_opn,cnt_cls):
            if len(path)==n*2:
                res.append(''.join(path[:]))
                return
            if cnt_opn<n:
                path.append('(')
                backtrack(cnt_opn+1,cnt_cls)
                path.pop()
            if cnt_cls<cnt_opn:
                path.append(')')
                backtrack(cnt_opn,cnt_cls+1)
                path.pop()
        backtrack(0,0)
        return res