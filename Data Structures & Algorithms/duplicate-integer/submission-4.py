class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s=set()
        for i in nums:
            s.add(i)

        print(s)
        return len(s) != len(nums)


        