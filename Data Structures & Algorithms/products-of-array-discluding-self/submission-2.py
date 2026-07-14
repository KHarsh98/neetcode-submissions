class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = []
        for index, num in enumerate(nums):
            total = 1

            for i, n in enumerate(nums):
                if (i != index):
                    total*=n

            res.append(total)

        return res
            
        