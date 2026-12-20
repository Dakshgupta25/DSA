class Solution(object):
    def findEvenNumbers(self, digits):
        digits.sort()
        res = set()
        path = []
        def solve():
            if len(path) == 3:
                num = path[0]*100 + path[1]*10 + path[2]
                if path[0] != 0 and path[2] % 2 == 0:
                    res.add(num)
                return
            for i in range(len(digits)):
                if i in used:
                    continue
                if i > 0 and digits[i] == digits[i-1] and i-1 not in used:
                    continue
                used.add(i)
                path.append(digits[i])
                solve()
                path.pop()
                used.remove(i)
        used = set()
        solve()
        return sorted(res)