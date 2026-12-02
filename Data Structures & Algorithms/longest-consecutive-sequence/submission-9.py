class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums=set(nums)
        nums=list(nums)
        nums.sort()
        i=1
        cur=nums[0]
        count=1
        arr=list()
        while i < len(nums):
            if cur+1==nums[i]:
                count+=1
                cur=nums[i]
                i+=1
            else:
                arr.append(count)
                count=1
                cur=nums[i]
                i+=1
        arr.append(count)
        return max(arr)

