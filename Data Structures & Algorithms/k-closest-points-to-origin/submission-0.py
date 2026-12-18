import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        heap = []

        for p in points:
            distance = p[0]**2 + p[1]**2
            if len(heap) < k:
                heapq.heappush(heap, (-1 * distance, p))
            else:
                heapq.heappushpop(heap, (-1 * distance, p))
        return [p[1] for p in heap]

            