class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        res=[]
        n=len(candidates)
        def solve(i,cur,s):
            if s==target:
                res.append(cur[:])
                return
            if s>target or i>=n:
                return
            cur.append(candidates[i])
            solve(i,cur,s+candidates[i])
            cur.pop()
            solve(i+1,cur,s)
            return
        solve(0,[],0)
        return res