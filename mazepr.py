import random
from collections import deque

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def in_bounds_and_open(grid, r, c):
    return 0 <= r < len(grid) and 0 <= c < len(grid[0]) and grid[r][c] == 0


def rebuild_path(parent, goal):
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    return path[::-1]


def generate_maze(rows, cols, seed=None):
    if rows < 3 or cols < 3 or rows % 2 == 0 or cols % 2 == 0:
        raise ValueError("rows and cols must be odd numbers >= 3")

    rng = random.Random(seed)
    grid = [[1] * cols for _ in range(rows)]
    grid[1][1] = 0
    stack = [(1, 1)]

    while stack:
        r, c = stack[-1]
        options = []
        for dr, dc in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            nr, nc = r + dr, c + dc
            if 0 < nr < rows - 1 and 0 < nc < cols - 1 and grid[nr][nc] == 1:
                options.append((nr, nc, dr, dc))

        if options:
            nr, nc, dr, dc = rng.choice(options)
            grid[r + dr // 2][c + dc // 2] = 0
            grid[nr][nc] = 0
            stack.append((nr, nc))
        else:
            stack.pop()

    return grid


def solve_bfs(grid, start, goal):
    visited_order = []
    if not in_bounds_and_open(grid, *start) or not in_bounds_and_open(grid, *goal):
        return None, visited_order

    queue = deque([start])
    parent = {start: None}

    while queue:
        r, c = queue.popleft()
        visited_order.append((r, c))
        if (r, c) == goal:
            return rebuild_path(parent, goal), visited_order

        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if in_bounds_and_open(grid, nr, nc) and (nr, nc) not in parent:
                parent[(nr, nc)] = (r, c)
                queue.append((nr, nc))

    return None, visited_order


def solve_dfs(grid, start, goal):
    visited_order = []
    if not in_bounds_and_open(grid, *start) or not in_bounds_and_open(grid, *goal):
        return None, visited_order

    stack = [(start, None)]
    parent = {}

    while stack:
        node, par = stack.pop()
        if node in parent:
            continue
        parent[node] = par
        visited_order.append(node)

        if node == goal:
            return rebuild_path(parent, goal), visited_order

        r, c = node
        for dr, dc in DIRECTIONS:
            nr, nc = r + dr, c + dc
            if in_bounds_and_open(grid, nr, nc) and (nr, nc) not in parent:
                stack.append(((nr, nc), node))

    return None, visited_order