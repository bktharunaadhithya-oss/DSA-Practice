class Solution(object):
    def diagonalSum(self, m):
        """
        :type mat: List[List[int]]
        :rtype: int
        """
        n=len(m)
        t=0
        for i in range(n):
            t+=m[i][i]
            t+=m[i][n-1-i]
        if n%2==1:
            t-=m[n//2][n//2]
        return t