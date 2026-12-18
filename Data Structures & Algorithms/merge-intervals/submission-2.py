class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        i = 0
        intervals.sort()
        # sort start time asc
        while i < len(intervals) - 1:
            # print(intervals[i])
            if intervals[i][1] >= intervals[i+1][0]: # merge cond.
                newInterval = [intervals[i][0], max(intervals[i][1], intervals[i+1][1])]
                # dont need to check start because sorted
                intervals.pop(i)
                intervals.pop(i)
                intervals.insert(i, newInterval)
            else:
                i += 1
        return intervals
            