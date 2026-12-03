class Solution(object):
    def minMovesToCaptureTheQueen(self, a, b, c, d, e, f):
        """
        :type a: int
        :type b: int
        :type c: int
        :type d: int
        :type e: int
        :type f: int
        :rtype: int
        """
        if a==e:
            if a!=c or d<min(b,f) or d>max(b,f):
                return 1
        if b==f:
            if b!=d or c<min(a,e) or c>max(a,e):
                return 1
        if abs(c-e)==abs(d-f):
            if abs(c-a)!=abs(d-b) or a<min(c,e) or a>max(c,e) or b<min(d,f) or b>max(d,f):
                return 1
        return 2