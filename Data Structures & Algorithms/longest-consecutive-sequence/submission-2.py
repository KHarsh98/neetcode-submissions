class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        ans = 0

        for n in numSet:
            isStart = n-1 not in numSet
            if (isStart):
                curr = 1
                j = n + 1 
                while(j in numSet):
                    curr+=1
                    j+=1
                
                ans = max(ans, curr)


        return ans



        