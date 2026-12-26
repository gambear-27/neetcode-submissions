class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res=0
        l=0
        r=len(heights)-1
        while(l<r):
            d=r-l
            f=min(heights[l],heights[r])*d
            if f>res:
                res=f
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1
        return res        