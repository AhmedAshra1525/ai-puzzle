from collections import deque

from problem import GOAL, build_path, fail, neighbors


def bfs(start):
    parent = {start: None}
    queue = deque([start])
    nodes = 0
    while queue:
        s = queue.popleft()
        nodes = nodes + 1
        if s == GOAL:
            return build_path(parent, s), nodes
        for n in neighbors(s):
            if n not in parent:
                parent[n] = s
                queue.append(n)
    return fail(nodes)
