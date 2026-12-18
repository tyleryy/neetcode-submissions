import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:

        # O(n) time
        # Idea: start from biggest rock and 2nd biggest and keep going down
        
        # make max heap (negate when pushing and popping)
        stones = [-s for s in stones]
        heapq.heapify(stones)

        # keep breaking 2 HEAVIEST stones
        while len(stones) > 1:
            curr = heapq.heappop(stones) * -1  # negate when popping
            second = heapq.heappop(stones) * -1 # negate when popping

            if second < curr:
                curr = curr - second
                heapq.heappush(stones, curr * -1) # negate when pushing
            elif second == curr:
                continue
            else:
                second = second - curr
                heapq.heappush(stones, second * -1) # negate when pushing

        return stones[0] * -1 if len(stones) > 0 else 0 
        # edge case where last two stones break each other and leave no stone


