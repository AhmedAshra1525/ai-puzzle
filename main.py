import time

from astar import astar
from bfs import bfs
from dfs import dfs
from dls import dls
from genetic import genetic
from greedy import greedy
from ida_star import ida_star
from ids import ids
from problem import START, is_solvable, manhattan, misplaced
from ucs import ucs


def board_lines(state):
    return [" ".join("_" if x == 0 else str(x) for x in state[r:r + 3])
            for r in range(0, 9, 3)]


def print_board(state):
    for line in board_lines(state):
        print(line)


def print_steps(path):
    for i, state in enumerate(path):
        print(f"Step {i}")
        print_board(state)
        if i != len(path) - 1:
            print()


def run(func, start):
    t0 = time.perf_counter()
    path, nodes = func(start)
    elapsed = time.perf_counter() - t0
    return {
        "path": path,
        "nodes": nodes,
        "time": elapsed,
        "moves": (len(path) - 1) if path else None,
        "status": "ok" if path else "no solution",
    }


ALGORITHMS = [
    ("Uninformed", "BFS",                 bfs),
    ("Uninformed", "DFS",                 dfs),
    ("Uninformed", "UCS",                 ucs),
    ("Uninformed", "DLS (limit=31)",      lambda s: dls(s, 31)),
    ("Uninformed", "IDS",                 ids),
    ("Informed",   "Greedy (Manhattan)",  lambda s: greedy(s, manhattan)),
    ("Informed",   "Greedy (Misplaced)",  lambda s: greedy(s, misplaced)),
    ("Informed",   "A* (Manhattan)",      lambda s: astar(s, manhattan)),
    ("Informed",   "A* (Misplaced)",      lambda s: astar(s, misplaced)),
    ("Informed",   "IDA* (Manhattan)",    lambda s: ida_star(s, manhattan)),
    ("Genetic",    "Genetic Algorithm",   genetic),
]


def main():
    start = START

    if not is_solvable(start):
        print("الـ start state ده مالوش حل.")
        return

    print("Start state:")
    print_board(start)
    print()

    # ---------- 1) A* (Manhattan) مع الـ Steps ----------
    print("Running A* (Manhattan) ...")
    print()
    r = run(lambda s: astar(s, manhattan), start)
    print_steps(r["path"])
    print()
    print(f"Time           : {r['time']:.4f} s")
    print(f"Nodes expanded : {r['nodes']}")
    print(f"Path length    : {r['moves']} moves")
    print()

    # ---------- 2) كل الـ algorithms ----------
    print("Running all algorithms...")
    print()
    results = []
    for typ, name, func in ALGORITHMS:
        res = run(func, start)
        results.append((typ, name, res))
        print(f"  done: {name}")
    print()

    print(f"{'Type':<10} {'Algorithm':<23} {'Time (s)':>8} {'Nodes':>9} {'Moves':>7}  Status")
    print("-" * 69)
    for typ, name, res in results:
        moves = res["moves"] if res["moves"] is not None else "-"
        print(f"{typ:<10} {name:<23} {res['time']:>8.4f} {res['nodes']:>9} {moves:>7}  {res['status']}")
    print()

    solved = [(name, res) for _, name, res in results if res["path"]]
    print(f"Fastest        : {min(solved, key=lambda x: x[1]['time'])[0]}")
    print(f"Fewest nodes   : {min(solved, key=lambda x: x[1]['nodes'])[0]}")
    print(f"Shortest path  : {min(solved, key=lambda x: x[1]['moves'])[0]}")


if __name__ == "__main__":
    main()
