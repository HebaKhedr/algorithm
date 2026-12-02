import argparse
import math

import matplotlib.pyplot as plt

from mst import kruskal, prim

BUILDINGS = ["Library", "Lab", "Admin", "Cafeteria", "Dorm", "Gym"]

CABLES = [
    ("Library", "Lab", 2),
    ("Lab", "Admin", 3),
    ("Admin", "Cafeteria", 3),
    ("Cafeteria", "Dorm", 4),
    ("Dorm", "Gym", 3),
    ("Library", "Admin", 5),
    ("Lab", "Cafeteria", 6),
    ("Cafeteria", "Gym", 6),
    ("Admin", "Dorm", 7),
    ("Lab", "Dorm", 8),
    ("Library", "Gym", 9),
]


def print_plan(title, chosen, total):
    print(title)
    for u, v, w in chosen:
        print(f"  {u:<10} - {v:<10} cost {w}")
    print(f"  cables: {len(chosen)}, total cost: {total}")


def draw(nodes, edges, chosen, save_path=None):
    positions = {}
    for i, name in enumerate(nodes):
        angle = 2 * math.pi * i / len(nodes)
        positions[name] = (math.cos(angle), math.sin(angle))

    chosen_set = {frozenset((u, v)) for u, v, _ in chosen}
    fig, ax = plt.subplots(figsize=(7, 7))

    for u, v, w in edges:
        (x1, y1), (x2, y2) = positions[u], positions[v]
        used = frozenset((u, v)) in chosen_set
        ax.plot([x1, x2], [y1, y2],
                color="#2e7d32" if used else "#bdbdbd",
                linewidth=3 if used else 1,
                linestyle="-" if used else "--",
                zorder=1)
        ax.text((x1 + x2) / 2, (y1 + y2) / 2, str(w), fontsize=10,
                ha="center", va="center", zorder=3,
                bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none"))

    for name, (x, y) in positions.items():
        ax.scatter(x, y, s=1400, color="#1565c0", zorder=2)
        ax.text(x, y, name, color="white", fontsize=8, ha="center", va="center", zorder=4)

    ax.set_title(f"Campus Cabling Planner - total cost {sum(w for _, _, w in chosen)}")
    ax.set_aspect("equal")
    ax.axis("off")

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
        print(f"Saved image to {save_path}")
    else:
        plt.show()


def main():
    parser = argparse.ArgumentParser(description="Campus Cabling Planner")
    parser.add_argument("--save", type=str, default=None)
    args = parser.parse_args()

    k_edges, k_total = kruskal(BUILDINGS, CABLES)
    p_edges, p_total = prim(BUILDINGS, CABLES)

    if k_edges is None:
        print("Some buildings cannot be connected.")
        return

    print_plan("Kruskal:", k_edges, k_total)
    print_plan("Prim:", p_edges, p_total)
    print("Same total cost:", k_total == p_total)

    draw(BUILDINGS, CABLES, k_edges, save_path=args.save)


if __name__ == "__main__":
    main()