import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.nums = nums
        heapq.heapify(self.nums)
        self.k = k
        i = len(self.nums)

        while i > k:
            heapq.heappop(self.nums)
            i -= 1

    def add(self, val: int) -> int:
        heapq.heappush(self.nums, val)
        i = len(self.nums)
        while i > self.k:
            heapq.heappop(self.nums)
            i -= 1
        return self.nums[0] # min heap is k elems, so 0th index will get the kth largest
        
