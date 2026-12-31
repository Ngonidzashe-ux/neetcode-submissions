"""
if not intervals:
    return []
Let res = [intervals[0]]

for each interval from index 1:
    note the end of the last interval in res
    if the current interval starts before the end of the previous:
        merge them together by updating the values of that lats interval
    else:
        just add the current interval to res
if we dont sort the intervals, then we have a situation like this 2, 3 1, 2 and we would have to consier both the end and start points when merging, but sorting gurantees us that each interval starts at least at the same time or later than the previous allowing the mergin to consider the end only


"""
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if not intervals:
            return []

        intervals.sort(key = lambda s: s[0])
        res = [intervals[0]]

        for i in range(1, len(intervals)):
            start, end = intervals[i]
            prevEnd = res[-1][1]
            if start > prevEnd:
                res.append([start, end])
            else:
                res[-1][1] = max(prevEnd, end)
        return res


        