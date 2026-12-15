import heapq

class Solution(object):
    def findKthLargest(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """
        n=len(nums)
        heapq.heapify(nums)

        k =n-k
        while k>0:
            x=heapq.heappop(nums)
            k-=1
        return heapq.heappop(nums)