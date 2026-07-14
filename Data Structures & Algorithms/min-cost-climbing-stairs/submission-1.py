class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        res = math.inf
        dic = {}
        def dfs(i):
            if i >= len(cost):
                return 0

            if i == len(cost)-1:
                dic[i] = cost[i]
                return cost[i]
            if i in dic:
                return dic[i]

            ans = min(dfs(i+1), dfs(i+2)) + cost[i]
            dic[i] = ans
            return ans


        res = min(dfs(0), dfs(1))

        return res



            

            

        