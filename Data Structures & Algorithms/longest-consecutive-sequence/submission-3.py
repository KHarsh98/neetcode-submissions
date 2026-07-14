class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ans = 0
        numSet = set(nums)


        for n in numSet:
            isStart = n-1 not in numSet
            
            if (isStart):
                count = 1

                curr = n
             
                while (curr+1 in numSet):
                    count+=1
                    curr+=1
                
                ans = max(ans, count)




        return ans



        