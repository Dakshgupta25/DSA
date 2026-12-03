class Solution(object):
    def solveNQueens(self, n):
        res=[]
        board=[["."]*n for _ in range(n)]

        listrow=[0]*n
        ud=[0]*(2*n-1)
        ld=[0]*(2*n-1)

        def solve(col):
            if col==n:
                res.append([''.join(row) for row in board])
                return
            
            for row in range(n):
                if listrow[row]==1 or ud[col+row]==1 or ld[n-1+col-row]==1:
                    continue

                listrow[row]=1
                ud[col+row]=1
                ld[n-1+col-row]=1
                board[row][col]="Q"

                solve(col+1)

                listrow[row]=0
                ud[col+row]=0
                ld[n-1+col-row]=0
                board[row][col]="."
        solve(0)
        return res
