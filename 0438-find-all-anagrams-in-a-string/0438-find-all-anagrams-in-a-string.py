class Solution(object):
    def findAnagrams(self, s, p):
        n = len(s)
        m = len(p)

        if m > n:
            return []

        p_count = [0] * 26
        s_count = [0] * 26

        for i in range(m):
            p_count[ord(p[i]) - ord('a')] += 1
            s_count[ord(s[i]) - ord('a')] += 1
        res = []

        if p_count == s_count:
            res.append(0)

        for i in range(m, n):
            # Add incoming character
            s_count[ord(s[i]) - ord('a')] += 1

            # Remove outgoing character
            s_count[ord(s[i-m]) - ord('a')] -= 1

            if p_count == s_count:
                res.append(i - m + 1)

        return res
