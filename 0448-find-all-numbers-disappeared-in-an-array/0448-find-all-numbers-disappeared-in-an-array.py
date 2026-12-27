class Solution(object):
    def findDisappearedNumbers(self, nums):
        n=[]
        s=set(nums)
        for i in range(1,len(nums)+1):
            if i in s:
                continue
            n.append(i)
        return n