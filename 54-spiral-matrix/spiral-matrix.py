class Solution(object):
    def spiralOrder(self, m):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        
        m1=[]
        t=0
        l=0
        r=len(m[0])-1
        b=len(m)-1
        while t<=b and l<=r:
            for i in range(l,r+1):
                m1.append(m[t][i])
            t+=1
            for i in range(t,b+1):
                m1.append(m[i][r])
            r-=1
            if t<=b:
                for i in range(r,l-1,-1):
                    m1.append(m[b][i])
                b-=1
            if l<=r:                
                for i in range(b,t-1,-1):
                    m1.append(m[i][l])
                l+=1
        return m1