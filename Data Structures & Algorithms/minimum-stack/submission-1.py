import heapq

class MinStack:

    def __init__(self):
        self.elements = []
        self.heap = []

    def push(self, val: int) -> None:
        self.elements.append(val)
        heapq.heappush(self.heap, val)

    def pop(self) -> None:
        elem = self.elements.pop()
        result = []
        heap_elem = None
        while elem != heap_elem:
            heap_elem = heapq.heappop(self.heap)
            result.append(heap_elem)
        result.pop()
        for r in result:
            heapq.heappush(self.heap, r)

    def top(self) -> int:
        return self.elements[-1]

    def getMin(self) -> int:
        return self.heap[0]

        
