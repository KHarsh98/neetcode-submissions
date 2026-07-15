class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        print(stones)
        while len(stones) > 1:
            x, y = heapq.heappop_max(stones), heapq.heappop_max(stones)

            if x > y:
                x = x-y
                heapq.heappush_max(stones, x)
        
        stones.append(0)
        return stones[0]