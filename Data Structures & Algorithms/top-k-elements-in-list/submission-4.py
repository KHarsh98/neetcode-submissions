class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = [[] for _ in range(len(nums)+1)]
        cnt = {}
        res = []

        for n in nums:
            cnt[n] = cnt.get(n, 0) + 1
        print(freq)
        print (cnt)
        for n, c in cnt.items():
            freq[c].append(n)

        print(freq)
        
        for i in range(len(freq)-1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res


        return res
                
            


       



