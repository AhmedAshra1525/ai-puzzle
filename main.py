import time

from astar import astar
from bfs import bfs
from dfs import dfs
from greedy import greedy
from problem import START, is_solvable
from ucs import ucs


def print_board(state):
    for row in range(3):
        line = ""
        for col in range(3):
            value = state[row * 3 + col]
            if value == 0:
                line = line + "_ "
            else:
                line = line + str(value) + " "
        print(line)


def print_steps(path):
    for i in range(len(path)):
        print("Step", i)
        print_board(path[i])
        print()


def run(func, start):
    start_time = time.time()
    path, nodes = func(start)
    seconds = time.time() - start_time
    if path:
        moves = len(path) - 1
        status = "ok"
    else:
        moves = None
        status = "no solution"
    return path, nodes, seconds, moves, status


ALGORITHMS = [
    ("Uninformed", "BFS", bfs),
    ("Uninformed", "DFS", dfs),
    ("Uninformed", "UCS", ucs),
    ("Informed", "Greedy", greedy),
    ("Informed", "A*", astar),
]


def main():
    if not is_solvable(START):
        print("الـ start state ده مالوش حل.")
        return

    print("Start state:")
    print_board(START)
    print()

    # 1) A* مع الخطوات
    print("Running A* ...")
    print()
    path, nodes, seconds, moves, status = run(astar, START)
    print_steps(path)
    print("Time           :", round(seconds, 4), "s")
    print("Nodes expanded :", nodes)
    print("Path length    :", moves, "moves")
    print()

    # 2) الخمسة كلهم وجدول المقارنة
    print("Running all algorithms...")
    print()
    results = []
    for algo in ALGORITHMS:
        path, nodes, seconds, moves, status = run(algo[2], START)
        results.append((algo[0], algo[1], nodes, seconds, moves, status))
        print("  done:", algo[1])
    print()

    print("Type       Algorithm    Time (s)     Nodes   Moves  Status")
    print("-" * 60)
    for r in results:
        print(r[0].ljust(10), r[1].ljust(12), str(round(r[3], 4)).rjust(8),
              str(r[2]).rjust(9), str(r[4]).rjust(7), " ", r[5])
    print()

    fastest = results[0]
    fewest = results[0]
    shortest = results[0]
    for r in results:
        if r[3] < fastest[3]:
            fastest = r
        if r[2] < fewest[2]:
            fewest = r
        if r[4] < shortest[4]:
            shortest = r
    print("Fastest        :", fastest[1])
    print("Fewest nodes   :", fewest[1])
    print("Shortest path  :", shortest[1])


if __name__ == "__main__":
    main()
