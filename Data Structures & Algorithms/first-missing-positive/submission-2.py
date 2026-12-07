class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        if max(nums)==0:
            return 1
        nums.sort()
        nums=[x for x in nums if x >=0]
        nums.insert(0,0)
        nums=set(nums)
        nums=list(nums)
        i=0
        for i,x in enumerate(nums,):
            if i!=x:
                return i
        return i+1