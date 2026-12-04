"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # we're going to want the arrays for starts and ends. every meeting that starts increments the count, every meeting that ends before the next meeting starts is minus a count. we just want the most number of concurrent meetings.
        if not intervals:
            return True
        starts, ends = [], []
        for interval in intervals:
            starts.append(interval.start)
            ends.append(interval.end)
        starts.sort()
        ends.sort()

        count = res = 0
        i = j = 0
        while i < len(intervals):
            if starts[i] < ends[j]:
                count += 1
                if count == 2:
                    return False
                i += 1
            else:
                count -= 1
                j += 1
        return True

        