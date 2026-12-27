from problem import GOAL, fail, manhattan, neighbors


def ida_star(start, h=manhattan):
    nodes = 0

    def search(path, on_path, g, threshold):
        nonlocal nodes
        s = path[-1]
        f = g + h(s)
        if f > threshold:
            return f
        nodes += 1
        if s == GOAL:
            return True
        minimum = float("inf")
        for n in neighbors(s):
            if n not in on_path:
                path.append(n)
                on_path.add(n)
                t = search(path, on_path, g + 1, threshold)
                if t is True:
                    return True
                if t < minimum:
                    minimum = t
                path.pop()
                on_path.discard(n)
        return minimum

    threshold = h(start)
    path = [start]
    while True:
        t = search(path, {start}, 0, threshold)
        if t is True:
            return path, nodes
        if t == float("inf"):
            return fail(nodes)
        threshold = t
