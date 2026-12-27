class Solution(object):
    def sortedSquares(self, nums):
        r=[i*i for i in nums]
        r.sort()
        return r