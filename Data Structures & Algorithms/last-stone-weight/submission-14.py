class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = [-stone for stone in stones]
        heapq.heapify(heap)

        while len(heap) > 1:
            a = -heapq.heappop(heap)
            b =  -heapq.heappop(heap)

            if a != b:
                heapq.heappush(heap, -(a - b))
        
        if not heap:
            return 0
        
        return -heap[0]