class Solution(object):
    def totalNQueens(self, n):
        """
        :type n: int
        :rtype: int
        """
        self.res=0
        listrow=[0]*n
        ud=[0]*(2*n-1)
        ld=[0]*(2*n-1)

        def solve(col):
            if col==n:
                self.res+=1
                return
            
            for row in range(n):
                if listrow[row]==1 or ud[col+row]==1 or ld[col-row+n-1]==1:
                    continue
                
                listrow[row]=1
                ud[col+row]=1
                ld[col-row+n-1]=1

                solve(col+1)

                listrow[row]=0
                ud[col+row]=0
                ld[col-row+n-1]=0
        solve(0)
        return self.res