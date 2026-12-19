class Solution(object):
    def tribonacci(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n==0:
            return 0
        elif n<=2:
            return 1
        f=0
        s=1
        t=1

        for i in range(3,n+1):
            x=f+s+t
            f=s
            s=t
            t=x
        return t