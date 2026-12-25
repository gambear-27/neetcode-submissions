
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)-2):

            if i > 0 and nums[i] == nums[i-1]:
                continue

            low = i+1
            high = len(nums)-1

            while low < high:

                if 0-nums[i] < nums[low]+nums[high]:
                    high -= 1

                elif 0-nums[i] > nums[low]+nums[high]:
                    low += 1

                else:
                    result.append([nums[i], nums[low], nums[high]])

                    low += 1
                    high -= 1

                    while low < high and nums[low] == nums[low-1]:
                        low += 1

                    while low < high and nums[high] == nums[high+1]:
                        high -= 1

        return result

             
                
            





         
        