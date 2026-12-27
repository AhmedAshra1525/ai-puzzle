from problem import GOAL, build_path, fail, neighbors


def dls(start, limit=31):
    parent = {start: None}
    best_depth = {start: 0}
    stack = [(start, 0)]
    nodes = 0
    while stack:
        s, d = stack.pop()
        if d > best_depth.get(s, float("inf")):
            continue                      # لقينا طريق أقصر للحالة دي بعدين
        nodes += 1
        if s == GOAL:
            return build_path(parent, s), nodes
        if d == limit:
            continue
        for n in neighbors(s):
            if d + 1 < best_depth.get(n, float("inf")):
                best_depth[n] = d + 1
                parent[n] = s
                stack.append((n, d + 1))
    return fail(nodes)
