class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = {}

        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        for n, c in count.items():
            if c > 1:
                return True

        return False
         