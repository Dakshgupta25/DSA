class Solution(object):
    def totalNumbers(self, digits):
        self.res = set()
        path = []
        used = [False] * len(digits)

        def solve():
            if len(path) == 3:
                if path[0] != 0 and path[2] % 2 == 0:
                    num = path[0]*100 + path[1]*10 + path[2]
                    self.res.add(num)
                return

            for i in range(len(digits)):
                if used[i]:
                    continue

                used[i] = True
                path.append(digits[i])

                solve()

                path.pop()
                used[i] = False

        solve()
        return len(self.res)