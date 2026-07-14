class Solution:
    def rob(self, nums: List[int]) -> int:
        dic = {}
        
        def dfs(i):
            if i >= len(nums):
                return 0
            if i in dic:
                return dic[i]

            dic[i] = max(dfs(i+2) + nums[i], dfs(i+1))
            return dic[i]

        ans = dfs(0)

        return ans