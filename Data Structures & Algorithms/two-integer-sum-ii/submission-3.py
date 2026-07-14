class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers)-1

        while l < r:
            sumC = numbers[l] + numbers[r]

            if sumC > target:
                r-=1
            elif sumC < target:
                l+=1
            else:
                return [1+l, 1+r]
            
        return [-1, -1]