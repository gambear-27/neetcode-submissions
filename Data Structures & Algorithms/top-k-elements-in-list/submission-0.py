class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums.sort()
        freq=[]
        array=[]
        counter=1
        for i in range(len(nums)-1):
            if nums[i]==nums[i+1]:
                counter+=1
            else:
                freq.append(counter)
                counter=1
        freq.append(counter)        
        nums=sorted(set(nums))
        for i in range(k):
                greatest=nums[freq.index(max(freq))]
                array.append(greatest)
                freq[freq.index(max(freq))]=-1
        return array                


