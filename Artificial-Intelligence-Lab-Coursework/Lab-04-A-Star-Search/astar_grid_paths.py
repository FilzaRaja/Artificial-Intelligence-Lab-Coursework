import heapq

def heuristic(a, b):
    """Calculates Manhattan distance heuristic."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def get_neighbors(grid, pos):
    """Returns valid neighbors (up, down, left, right) of a position."""
    rows, cols = len(grid), len(grid[0])
    r, c = pos
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    neighbors = []

    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
            neighbors.append((nr, nc))

    return neighbors

def astar(grid, start, goal, max_paths=3):
    """Performs A* search on a 2D grid and finds multiple paths."""
    open_list = []  # Priority queue
    heapq.heappush(open_list, (0, start, [start]))  # (total cost, position, path)

    paths = []  # Store multiple paths
    seen = set()

    while open_list and len(paths) < max_paths:
        _, current, path = heapq.heappop(open_list)  # Get lowest cost node

        if current == goal:
            paths.append(path)  # Store the path
            continue

        for neighbor in get_neighbors(grid, current):
            if neighbor not in path:  # Avoid cycles
                new_path = path + [neighbor]
                cost = len(new_path) - 1 + heuristic(neighbor, goal)
                heapq.heappush(open_list, (cost, neighbor, new_path))

    return paths if paths else None  # Return multiple paths or None if no path found

def visualize_path(grid, path):
    """Displays the grid with the found path."""
    if not path:
        print("No path found!")
        return

    grid_copy = [row[:] for row in grid]  # Copy grid

    for r, c in path[1:-1]:  # Mark path
        grid_copy[r][c] = 2

    sr, sc = path[0]  # Start
    gr, gc = path[-1]  # Goal
    grid_copy[sr][sc], grid_copy[gr][gc] = 3, 4

    symbols = {0: '.', 1: '#', 2: '*', 3: 'S', 4: 'G'}
    print("\nGrid Visualization:")
    for row in grid_copy:
        print(" ".join(symbols[cell] for cell in row))

# Define a 5x5 grid (0 = open space, 1 = obstacle)
grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 1, 0],
    [0, 1, 0, 0, 0],
    [0, 0, 0, 0, 0]
]

start = (0, 0)
goal = (4, 4)

paths = astar(grid, start, goal, max_paths=3)

if paths:
    print(f"\n{len(paths)} path(s) found:")
    for idx, path in enumerate(paths, start=1):
        print(f"Path {idx}: {path}")
        visualize_path(grid, path)
else:
    print("\nNo path found.")
