class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # O(n log n) runtime
        # O(n) memory
        
        # get freqs
        freq = {}
        for n in nums:
            if n not in freq:
                freq[n] = 1
            else:
                freq[n] += 1
        
        # sort dict by max value/freq and return the top k
        return [n[0] for n in sorted(freq.items(), key = lambda x: -x[1])[:k]]