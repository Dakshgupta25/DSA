
class Solution(object):
    def wordBreak(self, s, wordDict):
        words = set(wordDict)
        dp = {}

        def solve(i):
            if i == len(s):
                return True

            if i in dp:
                return dp[i]

            for j in range(i + 1, len(s) + 1):
                word = s[i:j]

                if word in words and solve(j):
                    dp[i] = True
                    return True

            dp[i] = False
            return False

        return solve(0)
