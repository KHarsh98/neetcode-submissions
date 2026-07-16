class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []
        heapq.heapify(maxHeap)
        for x, y in points:

            dist = -(math.sqrt(x ** 2 + y ** 2))
            heapq.heappush(maxHeap, [dist, x, y])

            while len(maxHeap) > k:
                dist = heapq.heappop(maxHeap)

        ans = []
        while len(maxHeap) > 0:
            dist, x, y = heapq.heappop(maxHeap)
            ans.append([x,y])


        return ans