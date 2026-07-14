class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # BRUTE FORCE Solution - (N^2)

        # res = []
        # for index, num in enumerate(nums):
        #     total = 1

        #     for i, n in enumerate(nums):
        #         if (i != index):
        #             total*=n

        #     res.append(total)

        # return res
            
        # linear time - division method
        res = []

        prod, zero_cnt = 1, 0
        for num in nums:
            if num == 0:
                zero_cnt+=1                
            if zero_cnt <= 1 and num !=0:
                prod *= num
        
        if zero_cnt >=2:
            return [0 for i in range(0, len(nums))]
        
        for num in nums:
            if (num == 0):
                res.append(prod)
                continue
            if zero_cnt == 1:
                res.append(0)
                continue

            res.append(int(prod/num))
        
        return res
            

        