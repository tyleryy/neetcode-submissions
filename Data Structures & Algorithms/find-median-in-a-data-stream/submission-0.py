import heapq
class MedianFinder:

    def __init__(self):
        self.stream = []
        self.mid = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.stream, num)
        

    def findMedian(self) -> float:
        
        kSmallest = heapq.nsmallest((len(self.stream) // 2) + 1, self.stream)
        if len(self.stream) % 2 == 0:
            return (kSmallest[-1] + kSmallest[-2]) / 2
        else:
            return kSmallest[-1]
        