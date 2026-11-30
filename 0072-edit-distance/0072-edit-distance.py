class Solution(object):
    def minDistance(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: int
        """
        n=len(word1)
        m=len(word2)

        dp=[[-1]*m for _ in range(n)]

        def solve(i,j):
            if j==-1:
                return i+1
            if i==-1:
                return j+1

            if dp[i][j]!=-1:
                return dp[i][j]
            
            if word1[i]==word2[j]:
                dp[i][j]=solve(i-1,j-1)
            else:
                dp[i][j]=1+ min(solve(i-1,j-1),solve(i,j-1),solve(i-1,j))
            return dp[i][j]
        
        return solve(n-1,m-1)