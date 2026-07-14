class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = {}

        for n in nums:
            cnt[n] = cnt.get(n, 0) + 1

        res = []
        counts = list(cnt.values())
        nums = list(cnt.keys())
        
        while k > 0:
            i = counts.index(max(counts))
            res.append(nums[i])

            del counts[i]
            del nums[i]
            k-=1
            
            
            


        return res