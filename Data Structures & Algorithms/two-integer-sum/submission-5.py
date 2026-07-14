class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        n_to_i = {}
        for i, n in enumerate(nums):
            complement = target - n
            if complement in n_to_i:
                return [n_to_i[complement], i]

            n_to_i[n] = i

        