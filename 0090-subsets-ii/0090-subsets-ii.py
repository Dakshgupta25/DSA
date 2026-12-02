class Solution(object):
    def subsetsWithDup(self, nums):
        nums.sort()
        res = []
        n = len(nums)

        def solve(start, path):
            res.append(path[:])

            for i in range(start, n):
                if i > start and nums[i] == nums[i-1]:
                    continue

                path.append(nums[i])
                solve(i + 1, path)
                path.pop()

        solve(0, [])
        return res
