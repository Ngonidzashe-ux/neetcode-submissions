"""
Understand: Insert newInterval in such a way that the intervals are still sorted and there is no overlapping intervals.

Plan:
    Lets consider eaach individual interval in intervals list:
        if new interval starts earlier than current interval:
            add new inter


"""


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        for i in range(len(intervals)):
            #new interval is finishes before current starts
            if newInterval[1] < intervals[i][0]:
                res.append(newInterval)
                return res + intervals[i:]
            
            #new interval starts after the current finishes:
            elif newInterval[0] > intervals[i][1]:
                res.append(intervals[i])
            
            #There is overlap between current interval and the newInterval
            else:
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
        res.append(newInterval)
        return res

        