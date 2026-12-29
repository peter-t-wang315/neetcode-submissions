class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
# Helper function
        def islandConverter(y,x):
            # if on non-island piece or out of bounds, return
            if y < 0 or y >= len(grid) or x < 0 or x >= len(grid[y]) or grid[y][x] != "1":
                return

            # turn island piece into non-island piece
            grid[y][x] = 0
            # go all directions from current piece
            islandConverter(y-1, x)
            islandConverter(y+1, x)
            islandConverter(y, x-1)
            islandConverter(y, x+1)

        islandCount = 0
        # iterate entire board
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                # if hit island piece add to output and run helper
                if grid[y][x] == "1":
                    islandCount += 1
                    islandConverter(y,x)

        return islandCount