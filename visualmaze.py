import argparse

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

from maze_solver import generate_maze, solve_bfs, solve_dfs

OPEN, WALL, EXPLORED, PATH, START, GOAL = 0, 1, 2, 3, 4, 5
COLORS = ["white", "black", "#9ecae1", "#fdd835", "#2e7d32", "#c62828"]
CMAP = ListedColormap(COLORS)


def print_comparison(bfs_path, bfs_order, dfs_path, dfs_order):
    print(f"BFS: path = {len(bfs_path)} cells, explored = {len(bfs_order)} cells")
    print(f"DFS: path = {len(dfs_path)} cells, explored = {len(dfs_order)} cells")
    if len(dfs_path) > len(bfs_path):
        print(f"-> DFS path is {len(dfs_path) - len(bfs_path)} cells longer than the shortest.")
    else:
        print("-> DFS got lucky: its path is as short as BFS.")


def build_frame(grid, order, path, step, start, goal):
    img = np.array(grid, dtype=int)
    for r, c in order[:step]:
        img[r, c] = EXPLORED
    if step >= len(order):
        for r, c in path:
            img[r, c] = PATH
    img[start] = START
    img[goal] = GOAL
    return img


def animate(grid, start, goal, bfs, dfs, speed=3, save_path=None):
    bfs_path, bfs_order = bfs
    dfs_path, dfs_order = dfs

    fig, axes = plt.subplots(1, 2, figsize=(11, 5.5))
    titles = ["BFS (shortest path)", "DFS (any path)"]
    images = []
    for ax, title in zip(axes, titles):
        im = ax.imshow(np.array(grid), cmap=CMAP, vmin=0, vmax=5)
        ax.set_title(title)
        ax.axis("off")
        images.append(im)

    total_steps = max(len(bfs_order), len(dfs_order))
    frames = list(range(0, total_steps + speed, speed)) + [total_steps + speed] * 15

    def update(step):
        for im, order, path in ((images[0], bfs_order, bfs_path),
                                (images[1], dfs_order, dfs_path)):
            im.set_data(build_frame(grid, order, path, step, start, goal))
        axes[0].set_xlabel(f"explored: {min(step, len(bfs_order))}  |  path: {len(bfs_path)}")
        axes[1].set_xlabel(f"explored: {min(step, len(dfs_order))}  |  path: {len(dfs_path)}")
        return images

    anim = FuncAnimation(fig, update, frames=frames, interval=40, blit=False, repeat=False)

    if save_path:
        anim.save(save_path, writer="pillow", fps=25)
        print(f"Saved animation to {save_path}")
    else:
        plt.show()


def main():
    parser = argparse.ArgumentParser(description="BFS vs DFS maze solver")
    parser.add_argument("--size", type=int, default=21)
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--speed", type=int, default=3)
    parser.add_argument("--save", type=str, default=None)
    args = parser.parse_args()

    size = args.size if args.size % 2 == 1 else args.size + 1
    maze = generate_maze(size, size, seed=args.seed)
    start, goal = (1, 1), (size - 2, size - 2)

    bfs = solve_bfs(maze, start, goal)
    dfs = solve_dfs(maze, start, goal)

    print_comparison(bfs[0], bfs[1], dfs[0], dfs[1])
    animate(maze, start, goal, bfs, dfs, speed=args.speed, save_path=args.save)


if __name__ == "__main__":
    main()