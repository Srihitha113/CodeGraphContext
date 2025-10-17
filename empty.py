def print_grid(grid):
    for r in grid:
        print(" ".join(str(x) for x in r))

def find_empty(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j
    return None

def valid(grid, num, pos):
    row, col = pos
    if num in grid[row]: return False
    if num in [grid[i][col] for i in range(9)]: return False
    start_row, start_col = (row//3)*3, (col//3)*3
    for i in range(start_row, start_row+3):
        for j in range(start_col, start_col+3):
            if grid[i][j] == num:
                return False
    return True

def solve(grid):
    empty = find_empty(grid)
    if not empty: return True
    row, col = empty
    for num in range(1, 10):
        if valid(grid, num, (row, col)):
            grid[row][col] = num
            if solve(grid): return True
            grid[row][col] = 0
    return False

sudoku = [
    [5,3,0,0,7,0,0,0,0],
    [6,0,0,1,9,5,0,0,0],
    [0,9,8,0,0,0,0,6,0],
    [8,0,0,0,6,0,0,0,3],
    [4,0,0,8,0,3,0,0,1],
    [7,0,0,0,2,0,0,0,6],
    [0,6,0,0,0,0,2,8,0],
    [0,0,0,4,1,9,0,0,5],
    [0,0,0,0,8,0,0,7,9]
]

solve(sudoku)
print("✅ Solved Sudoku:")
print_grid(sudoku)
