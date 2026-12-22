# Insert Interval (Medium)
# https://www.geeksforgeeks.org/problems/insert-interval-1666733333/1
class Solution:
    def insertInterval(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        start, end = newInterval
        i = 0
        n = len(intervals)
        while i < n and intervals[i][1] < start:
            result.append(intervals[i])
            i += 1
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        result.append([start, end])
        while i < n:
            result.append(intervals[i])
            i += 1
        return result
