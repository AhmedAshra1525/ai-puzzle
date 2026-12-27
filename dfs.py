from problem import GOAL, build_path, fail, neighbors


def dfs(start):
    parent = {start: None}
    stack = [start]
    visited = set()
    nodes = 0
    while stack:
        s = stack.pop()
        if s in visited:
            continue
        visited.add(s)
        nodes = nodes + 1
        if s == GOAL:
            return build_path(parent, s), nodes
        for n in neighbors(s):
            if n not in visited:
                parent[n] = s
                stack.append(n)
    return fail(nodes)
