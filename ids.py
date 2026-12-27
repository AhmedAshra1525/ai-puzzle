from problem import GOAL, fail, neighbors


def ids(start, max_depth=40):
    nodes = [0]                        # list عشان الدالة الداخلية تعدّلها

    def search(s, depth, limit, path):
        nodes[0] = nodes[0] + 1
        if s == GOAL:
            return True
        if depth == limit:
            return False
        for n in neighbors(s):
            if n not in path:          # منكررش حالة في نفس الطريق
                path.append(n)
                if search(n, depth + 1, limit, path):
                    return True
                path.pop()
        return False

    for limit in range(max_depth + 1):
        path = [start]
        if search(start, 0, limit, path):
            return path, nodes[0]
    return fail(nodes[0])
