
class Solution(object):
    def reverseStr(self, s, k):
        res = ""
        i = 0

        while i < len(s):
            res += s[i:i+k][::-1]
            res += s[i+k:i+2*k]
            i += 2*k

        return res
        
