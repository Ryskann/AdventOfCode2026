from pathlib import Path
import numpy as np
from numpy.typing import NDArray

INPUT_PATH = Path(__file__).parent / "inputs" / "input.txt"

TREE_MARKER = "#"

def get_map(file_path: Path) -> NDArray[np.bool_]:
    with open(file_path) as f:
        grid = np.array([list(line.strip()) for line in f if line.strip()])
        return grid == TREE_MARKER

#Check for grid alligned square staring from top left of each square
def square_from(grid: NDArray[np.bool_], x: int, y: int) -> int:
    #Check if the top left corner is a tree
    if not grid[x, y]:
        return 0
    #Get tree in the same row and column
    x_trees = np.flatnonzero(grid[x, y + 1:])
    y_trees = np.flatnonzero(grid[x + 1:, y])
    #Get the common sizes of squares that can be formed from the top left corner
    common_sizes = np.intersect1d(x_trees, y_trees, assume_unique=True)
    if common_sizes.size == 0:
        return 0
    bottom_right_corners = grid[x + common_sizes + 1, y + common_sizes + 1]
    return int(np.sum(bottom_right_corners))

def get_rel_potential_top_right_corners(grid: NDArray[np.bool_], x: int, y: int) -> NDArray[np.intp]:
    return np.argwhere(grid[x + 1:, y + 1:]) + [1, 1] #bottom right quadrant check relative to x, y

#Check only for rotated square starting from top left of each square
def rotated_square_from(grid: NDArray[np.bool_], x: int, y: int) -> int:
    #Check if the top left corner is a tree
    if not grid[x, y]:
        return 0
    rows, cols = grid.shape
    rel_tr = get_rel_potential_top_right_corners(grid, x, y)
    if rel_tr.size == 0:
        return 0
    #Top right relative coordinates
    dx = rel_tr[:, 0]
    dy = rel_tr[:, 1]
    #Bottom left grid coordinates
    bl_x = x + dy
    bl_y = y - dx
    #Bottom right grid coordinates
    br_x = x + dy + dx
    br_y = y - dx + dy
    #Check for out of bounds coordinates
    in_bounds = (
        (bl_x >= 0) & (bl_x < rows) &
        (bl_y >= 0) & (bl_y < cols) &
        (br_x >= 0) & (br_x < rows) &
        (br_y >= 0) & (br_y < cols)
    )
    bl_x, bl_y = bl_x[in_bounds], bl_y[in_bounds]
    br_x, br_y = br_x[in_bounds], br_y[in_bounds]
    #Sum of in bounds squares
    return int(np.sum(grid[bl_x, bl_y] & grid[br_x, br_y]))


def count_tree_square(grid: NDArray[np.bool_], rotated: bool = False) -> int:
    square_count = 0
    rows, cols = grid.shape
    for x in range(rows - 1):
        for y in range(cols - 1):
            square_count += square_from(grid, x, y)
            if rotated:
                square_count += rotated_square_from(grid, x, y)       
    return square_count

if __name__ == "__main__":
    grid = get_map(INPUT_PATH)
    square_count = count_tree_square(grid)
    print("Day 3 part 1 result:", square_count)

    rotated_square_count = count_tree_square(grid, rotated=True)
    print("Day 3 part 2 result:", rotated_square_count)
