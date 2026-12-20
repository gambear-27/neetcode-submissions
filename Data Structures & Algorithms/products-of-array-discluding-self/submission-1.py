class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_array=[]
        prefix=1
        prefix_array.append(1)
        for i in range(len(nums)-1):
         prefix=prefix*nums[i]
         prefix_array.append(prefix)
        suffix=1
        for i in range(len(nums)-1,-1,-1):
            prefix_array[i]=prefix_array[i]*suffix
            suffix*=nums[i]
        return prefix_array
            

        
        