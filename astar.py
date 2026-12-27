import heapq
from itertools import count

from problem import GOAL, build_path, fail, neighbors


def astar(start, h):
    parent = {start: None}
    best_g = {start: 0}
    tie = count()
    heap = [(h(start), next(tie), 0, start)]
    closed = set()
    nodes = 0
    while heap:
        _, _, g, s = heapq.heappop(heap)
        if s in closed:
            continue
        closed.add(s)
        nodes += 1
        if s == GOAL:
            return build_path(parent, s), nodes
        for n in neighbors(s):
            ng = g + 1
            if ng < best_g.get(n, float("inf")):
                best_g[n] = ng
                parent[n] = s
                heapq.heappush(heap, (ng + h(n), next(tie), ng, n))
    return fail(nodes)
