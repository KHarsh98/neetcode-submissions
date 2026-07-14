class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        for i, n in enumerate(temperatures):

            for j in range(i+1, len(temperatures)):
                if temperatures[j] > n:
                    res[i] = j-i
                    break

        return res

        