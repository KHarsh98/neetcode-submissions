class Solution:
    cache = {}
    def climbStairs(self, n: int) -> int:
        if n in self.cache:
            return self.cache[n]
        if n == 0:
            return 1
        
        ans = 0
        
        if n >= 2:
            ans += self.climbStairs(n-2)
        if n >= 1:
            ans += self.climbStairs(n-1)

        self.cache[n] = ans
        
        return ans

