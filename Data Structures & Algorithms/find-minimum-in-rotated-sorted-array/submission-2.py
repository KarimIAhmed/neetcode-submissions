class Solution:
    def findMin(self, nums: List[int]) -> int:
        min=1001
        start=0
        end=len(nums)-1
        while start<=end:
            middle=(start+end)//2
            print(nums[middle])
            if nums[middle]<min:
                min=nums[middle]
                if nums[middle]<nums[end]:
                    end=middle-1
                else:
                    start=middle+1
            elif nums[middle]>min:
                if nums[middle]<nums[end]:
                    end=middle-1
                else:
                    start=middle+1
        return min