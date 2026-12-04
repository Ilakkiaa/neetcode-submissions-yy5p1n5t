class Solution:
    def search(self, nums: List[int], target: int) -> int:
        s=0
        e=len(nums)
        for i in range(len(nums)):
            mid= (s+e)//2
            if nums[i]==target:
                return i
            elif nums[i]>target:
                e-=1
            else:
                s+=1
        return -1
        