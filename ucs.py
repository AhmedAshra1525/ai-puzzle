import heapq
from itertools import count

from problem import GOAL, build_path, fail, neighbors


def ucs(start):
    parent = {start: None}
    best_g = {start: 0}
    tie = count()
    heap = [(0, next(tie), start)]
    closed = set()
    nodes = 0
    while heap:
        g, _, s = heapq.heappop(heap)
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
                heapq.heappush(heap, (ng, next(tie), n))
    return fail(nodes)
