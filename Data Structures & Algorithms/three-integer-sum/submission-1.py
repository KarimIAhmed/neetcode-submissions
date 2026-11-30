class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sol=[]
        nums.sort()
        print(nums)
        x=0
        while x < len(nums)-2:
            y=x+1
            z=len(nums)-1
            while y<z:
                if nums[x]+nums[y]+nums[z] == 0:
                    sol.append([nums[x],nums[y],nums[z]])
                    y+=1
                    z-=1
                    while y<z and nums[y]==nums[y-1]:
                        y+=1
                    while z>y and nums[z]==nums[z+1]:
                        z-=1    
                elif nums[x]+nums[y]+nums[z]<0:
                    y+=1
                else:
                    z-=1
            x+=1
            while x<len(nums) and nums[x]==nums[x-1]:
                x+=1
        return sol