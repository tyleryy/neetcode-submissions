class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        res = [] # parsed intervals

        for i, interval in enumerate(intervals):

            # insert case: before
            if newInterval[1] < interval[0]: # newInterval end before next interval start
                res.append(newInterval) # insert new interval at index i
                return res + intervals[i:] # add rest to res
            # insert case: after (continue case)
            elif newInterval[0] > interval[1]: # newInterval after the current interval
                res.append(interval) # newInterval could still merge with future intervals
                # adding intervals to res
            # merge case
            elif newInterval[0] <= interval[1] and newInterval[1] >= interval[0]:
                newInterval = [min(newInterval[0], interval[0]), max(newInterval[1], interval[1])]

        res.append(newInterval)
        
        return res