class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)

        for num in nums:
            count[num]+=1
        
        
        sortedCount = sorted(count.items(), key=lambda x:x[1], reverse=True)
        print(sortedCount)
        sortedCountMostFreq = sortedCount[0:k]
        print(sortedCountMostFreq)

        return list(dict(sortedCountMostFreq).keys())
            

        