import heapq
from itertools import count

from problem import GOAL, build_path, fail, neighbors


def greedy(start, h):
    parent = {start: None}
    tie = count()
    heap = [(h(start), next(tie), start)]
    closed = set()
    nodes = 0
    while heap:
        _, _, s = heapq.heappop(heap)
        if s in closed:
            continue
        closed.add(s)
        nodes += 1
        if s == GOAL:
            return build_path(parent, s), nodes
        for n in neighbors(s):
            if n not in closed and n not in parent:
                parent[n] = s
                heapq.heappush(heap, (h(n), next(tie), n))
    return fail(nodes)
