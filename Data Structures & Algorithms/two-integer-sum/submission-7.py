class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        for i, n in enumerate(nums):
            j = 0
            while (j < len(nums)):
                if n+nums[j] == target and j!=i:
                    return[i, j]

                else: j+=1



        return []