"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        end_times = []
        start_times = []

        for interval in intervals:
            start_times.append(interval.start)
            end_times.append(interval.end)

        start_times.sort()
        end_times.sort()

        i = 0
        j = 0
        curr = 0
        minRooms = 0
        while i < len(start_times):

            if start_times[i] < end_times[j]:
                curr += 1
                i += 1
            elif start_times[i] > end_times[j]:
                curr -= 1
                j += 1
            else:
                i+=1
                j+=1

            minRooms = max(minRooms, curr)

        return minRooms

