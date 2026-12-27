from problem import GOAL, fail, neighbors


def ids(start, max_depth=40):
    nodes = 0

    def rec(s, depth, limit, path, on_path):
        nonlocal nodes
        nodes += 1
        if s == GOAL:
            return True
        if depth == limit:
            return False
        for n in neighbors(s):
            if n not in on_path:
                on_path.add(n)
                path.append(n)
                if rec(n, depth + 1, limit, path, on_path):
                    return True
                path.pop()
                on_path.discard(n)
        return False

    for limit in range(max_depth + 1):
        path = [start]
        if rec(start, 0, limit, path, {start}):
            return path, nodes
    return fail(nodes)
