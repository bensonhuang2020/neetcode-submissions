class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        dp = {}

        n, m = len(grid[0]), len(grid)

        def find_min(i, j):
            if (i, j) in dp:
                return dp[(i, j)]

            # if we're at the end, the path is just the value at that grid
            if i == m - 1 and j == n - 1:
                return grid[i][j]
            
            # if we're out of bounds, we never want to choose it so it's inf.
            if i >= m or j >= n:
                return float('inf')
            
            #otherweise, we just do the current value + min of the next step, either down or right.
            dp[(i, j)] = grid[i][j] + min(find_min(i + 1, j), find_min(i, j + 1))

            return dp[(i, j)] 
        
        return find_min(0, 0)