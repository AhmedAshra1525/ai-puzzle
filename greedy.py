import heapq

from problem import GOAL, build_path, fail, manhattan, neighbors


def greedy(start):
    parent = {start: None}
    counter = 0
    heap = [(manhattan(start), counter, start)]
    closed = set()
    nodes = 0
    while heap:
        _, _, s = heapq.heappop(heap)
        if s in closed:
            continue
        closed.add(s)
        nodes = nodes + 1
        if s == GOAL:
            return build_path(parent, s), nodes
        for n in neighbors(s):
            if n not in closed and n not in parent:
                parent[n] = s
                counter = counter + 1
                heapq.heappush(heap, (manhattan(n), counter, n))
    return fail(nodes)
