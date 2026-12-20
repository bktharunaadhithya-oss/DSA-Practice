class Solution(object):
    def transpose(self, m):
        """
        :type matrix: List[List[int]]
        :rtype: List[List[int]]
        """
        r=len(m)
        c=len(m[0])
        n=[[0]*r for i in range(c)]
        for i in range(r):
            for j in range(c):
                n[j][i]=m[i][j]
        return n