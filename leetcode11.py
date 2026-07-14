#Search in Rotated Sorted Array
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2
            if target==nums[m]:
                return m
            if nums[l]<=nums[m]:
                if nums[l] <= target < nums[m]:
                    r=m-1
                else:
                    l=m+1
            else:
                if nums[r] >= target > nums[m]:
                    l=m+1
                else:
                    r=m-1
        return -1
#Find Peak Element
class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        if not nums:
            return -1
        max_element=nums[0]
        max_index=0
        for i in range(1,len(nums)):
            if nums[i]>max_element:
                max_element=nums[i]
                max_index=i
        return max_index
    

    
