class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Bucket Sort
        # O(n) runtime
        
        # index = count
        count = [[] for _ in range(len(nums)+1)]

        # get freqs
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        
        # restructure freq to
        # list of lists
        # index is freq. count
        # list value is the elements that hold that count
        # ex. [[], [], [1,2], [], [4,5,6]]
        for n, c in freq.items():
            count[c].append(n)
        
        res = []

        # get top k freq by iterating backwards
        for i in range(len(count) - 1, 0, -1):
            for n in count[i]:
                res.append(n)
                if len(res) == k:
                    return res
        
