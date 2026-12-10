class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        m=len(matrix)
        n=len(matrix[0])
        result=[]
        top=0
        bottom=m-1
        left=0
        right=n-1
        while top <= bottom and left<=right:
            for col in range(left,right+1):
                result.append(matrix[top][col])
            top+=1
            for row in range(top,bottom+1):
                result.append(matrix[row][right])
            right-=1
            if top<=bottom:
                for y in range(right,left-1,-1):
                    result.append(matrix[bottom][y])
                bottom-=1
            if left<=right:
                for x in range(bottom,top-1,-1):
                    result.append(matrix[x][left])
                left+=1
            
        return result