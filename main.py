START = (1, 2, 0, 4, 8, 3, 7, 6, 5)      # 0 = الخانة الفاضية
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
GOAL_POS = {GOAL[i]: (i // 3, i % 3) for i in range(9)}

def neighbors(state):
    i = state.index(0)
    row, col = i // 3, i % 3
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            s = list(state)
            s[i], s[r * 3 + c] = s[r * 3 + c], s[i]
            result.append(tuple(s))
    return result

def manhattan(state):
    total = 0
    for i in range(9):
        if state[i] != 0:
            gr, gc = GOAL_POS[state[i]]
            total += abs(i // 3 - gr) + abs(i % 3 - gc)
    return total

def build_path(parent, state):
    path = [state]
    while parent[state] is not None:
        state = parent[state]
        path.append(state)
    return path[::-1]

def is_solvable(state):
    tiles = [v for v in state if v != 0]
    inv = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inv += 1
    return inv % 2 == 0

def fail(nodes):
    return None, nodes

if __name__ == "__main__":
    import time
    from astar import astar
    from bfs import bfs
    from dfs import dfs
    from greedy import greedy
    from ucs import ucs

    for name, func in [("BFS", bfs), ("DFS", dfs), ("UCS", ucs),
                       ("Greedy", greedy), ("A*", astar)]:
        t = time.time()
        path, nodes = func(START)
        print(name.ljust(8), str(nodes).rjust(7), "nodes,",
              len(path) - 1, "moves,", round(time.time() - t, 4), "s")
