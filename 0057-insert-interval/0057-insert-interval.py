class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        result = []
        i = 0
        n = len(intervals)

        #Phase1: -> Collect interval ending before new start(Before overlap)
        while(i<n and intervals[i][1] < newInterval[0]):

                result.append(intervals[i])
                i+=1

        #Phase2: -> Merge all overlapping with new interval(Merge Overlapping)
        while(i<n and intervals[i][0] <= newInterval[1]):
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i+=1

        result.append(newInterval)

        #Phase3: -> Collect everything remaining(After overlap)
        while(i<n):
            result.append(intervals[i])
            i+=1

        return result

        