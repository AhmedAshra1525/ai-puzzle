import heapq

from problem import GOAL, build_path, fail, manhattan, neighbors


def astar(start):
    parent = {start: None}
    best_g = {start: 0}
    counter = 0
    heap = [(manhattan(start), counter, 0, start)]   # (f = g + h، رقم ترتيبي، g، الحالة)
    closed = set()
    nodes = 0
    while heap:
        _, _, g, s = heapq.heappop(heap)
        if s in closed:
            continue
        closed.add(s)
        nodes = nodes + 1
        if s == GOAL:
            return build_path(parent, s), nodes
        for n in neighbors(s):
            new_g = g + 1
            if new_g < best_g.get(n, 999999):
                best_g[n] = new_g
                parent[n] = s
                counter = counter + 1
                heapq.heappush(heap, (new_g + manhattan(n), counter, new_g, n))
    return fail(nodes)
