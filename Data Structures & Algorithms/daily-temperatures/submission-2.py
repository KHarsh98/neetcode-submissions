class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        curr = 0
        for i, n in enumerate(temperatures):

            while stack and stack[-1][0] < n:
                _t, j = stack.pop()
                res[j] = i-j

            stack.append((n, i))

        return res

        