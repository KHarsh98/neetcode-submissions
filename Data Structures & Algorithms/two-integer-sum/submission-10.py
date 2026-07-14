class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l, r = 0, len(nums)-1
        A = []

        for i, num in enumerate(nums):
            A.append([num, i])
        
        A.sort()
        i, j = 0, len(nums)-1
        while l < r:
            s = A[l][0] + A[r][0]

            if s > target:
                r-=1
            elif s < target:
                l+=1
            else:
                return [min(A[l][1], A[r][1]), max(A[l][1], A[r][1])]

        return [-1, -1]