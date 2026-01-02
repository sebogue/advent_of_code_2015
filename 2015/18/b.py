with open("input.txt") as f:
    grid = [list(line.strip()) for line in f]

rows = len(grid)
cols = len(grid[0])
steps = 100

def count_on_neighbors(r, c, g):
    cnt = 0
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if g[nr][nc] == '#':
                    cnt += 1
    return cnt

grid[0][0] = grid[0][cols-1] = grid[rows-1][0] = grid[rows-1][cols-1] = '#'
for _ in range(steps):
    new_grid = [['.' for _ in range(cols)] for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            neighbors_on = count_on_neighbors(r, c, grid)
            if grid[r][c] == '#':
                new_grid[r][c] = '#' if neighbors_on in [2, 3] else '.'
            else:
                new_grid[r][c] = '#' if neighbors_on == 3 else '.'
    new_grid[0][0] = new_grid[0][cols-1] = new_grid[rows-1][0] = new_grid[rows-1][cols-1] = '#'
    grid = new_grid

on_count = sum(row.count('#') for row in grid)
print(on_count)
