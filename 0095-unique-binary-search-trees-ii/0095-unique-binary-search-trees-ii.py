class Solution(object):
    def generateTrees(self, n):

        def solve(start, end):

            if start > end:
                return [None]

            ans = []

            for i in range(start, end + 1):

                leftTrees = solve(start, i - 1)
                rightTrees = solve(i + 1, end)

                for left in leftTrees:
                    for right in rightTrees:

                        root = TreeNode(i)

                        root.left = left
                        root.right = right

                        ans.append(root)

            return ans

        return solve(1, n)
