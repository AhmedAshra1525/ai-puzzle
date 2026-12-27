from problem import GOAL, build_path, fail, neighbors


def dls(start, limit=31):
    parent = {start: None}
    best_depth = {start: 0}
    stack = [(start, 0)]              # (الحالة، العمق)
    nodes = 0
    while stack:
        s, depth = stack.pop()
        if depth > best_depth.get(s, 999999):
            continue                   # وصلنا للحالة دي قبل كده بطريق أقصر
        nodes = nodes + 1
        if s == GOAL:
            return build_path(parent, s), nodes
        if depth == limit:
            continue                   # وصلنا للحد، مننزلش أعمق
        for n in neighbors(s):
            if depth + 1 < best_depth.get(n, 999999):
                best_depth[n] = depth + 1
                parent[n] = s
                stack.append((n, depth + 1))
    return fail(nodes)
