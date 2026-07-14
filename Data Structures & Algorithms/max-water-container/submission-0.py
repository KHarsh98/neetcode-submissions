class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        l, r = 0, len(heights)-1
        res = 0

        
        while l < r:
            # find which is smaller
            diff = r-l
            curr = None
            if heights[l] < heights[r]:
                curr = heights[l] * diff
                l+=1
            else:
                curr = heights[r] * diff
                r-=1

            res = max(curr, res)

        return res

            
