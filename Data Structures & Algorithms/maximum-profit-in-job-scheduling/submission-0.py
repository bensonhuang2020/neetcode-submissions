class Solution:
    def jobScheduling(self, startTime: List[int], endTime: List[int], profit: List[int]) -> int:
        #think of it as a tree problem where we have a graph problem? 
        # it's actually a dp problem, we can tell cause we're trying to find the max of some job. every step of the way, we can either choose our current job, or we skip the job. if we take the current job, we have to keep going until we find at lesat 1 interval that it could grab. another thing, even if we "take" an interval, it won't get added to the cached/memo values automatically, it could still get skipped in favor of another one.
        intervals = sorted(zip(startTime, endTime, profit))
        memo = {}

        def dfs(i):
            if i == len(intervals):
                return 0
            if i in memo:
                return memo[i]
            
            res = dfs(i + 1)

            j = i + 1
            while j < len(intervals):
                # if the current end is less than the start of the next element, we can't use the next element
                if intervals[i][1] <= intervals[j][0]:
                    break
                j += 1
            
            res = max(res, intervals[i][2] + dfs(j))
            memo[i] = res
            return res
        
        # we can just return dfs(0) because it either takes the current element and any better profit that we can grab.
        return dfs(0)