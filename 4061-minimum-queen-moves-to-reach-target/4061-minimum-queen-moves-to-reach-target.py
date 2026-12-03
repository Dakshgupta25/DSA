class Solution(object):
    def minQueenMoves(self, source, target):
        """
        :type source: List[int]
        :type target: List[int]
        :rtype: int
        """
        if source==target:
            return 0
        elif source[0]+source[1]==target[0]+target[1] or source[0]==target[0] or source[1]==target[1] or source[1]-source[0]+8==target[1]-target[0]+8:
            return 1
        else:
            return 2
