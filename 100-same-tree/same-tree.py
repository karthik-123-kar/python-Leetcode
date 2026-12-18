# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if p is None and q is None:  #if not there any values it is also true
            return True
        if p is None or q is None:   #if one value having values  and and q is not having values return "False"
            return False
        if p.val != q.val:#if the vaules of the p and q are not equareturn"fasle"
            return False
        return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)   
        #checking both p.left values and right values and p and q valeus both are same return automatcally true