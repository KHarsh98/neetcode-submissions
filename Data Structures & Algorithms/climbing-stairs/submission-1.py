class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 0:
            return 1
        
        ans = 0
        
        if n >= 2:
            ans += self.climbStairs(n-2)
        if n >= 1:
            ans += self.climbStairs(n-1)
        
        return ans

