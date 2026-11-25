r, c = [int(x) for x in input().split()]
grid = [list(input()) for _ in range(r)]
grid = [list(l) for l in zip(*grid)]

for i in range(c):
    if grid[i].count("X") >= 1:
        for j in range(r):
            grid[i][j] = "*"

grid = [list(l) for l in zip(*grid)]

for row in grid:
    print("".join(row))