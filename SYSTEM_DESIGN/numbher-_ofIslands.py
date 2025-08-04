# The problem asks us to count the number of connected groups of '1' (land) in a 2D grid. Each group of connected '1's represents an island. We can find these groups using Depth-First Search (DFS) or Breadth-First Search (BFS).

# Steps of the Algorithm:
# Iterate over every cell in the grid using two loops (rows and columns).

# When you find a cell with '1' (unvisited land):

# Increment the island count.

# Run DFS from this cell to mark all connected land cells ('1') as visited by changing them to '0'.

# DFS ensures that every cell belonging to the current island is visited and won’t be counted again.

# At the end of the loops, the island count will represent the number of islands in the grid.

# What is DFS?
# Depth-First Search (DFS) is a graph traversal technique where we explore as far as possible along one branch (or direction) before backtracking.

# Here, the grid can be seen as a graph where each '1' cell is a node.

# DFS is implemented recursively:

# From the current cell, visit its neighbors (up, down, left, right) if they are land ('1').

# Mark each visited cell as '0' so it won’t be visited again.



class Solution:
    def numIslands(self, grid):
        if not grid:
            return 0
        
        rows, cols = len(grid), len(grid[0])
        islands = 0

        def dfs(r, c):
            # Check boundaries and water
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0":
                return
            grid[r][c] = "0"  # mark visited
            # Visit all 4 directions
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    islands += 1
                    dfs(r, c)

        return islands



grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
