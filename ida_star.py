from problem import GOAL, fail, manhattan, neighbors


def ida_star(start, h=manhattan):
    nodes = [0]                        # list عشان الدالة الداخلية تعدّلها

    def search(path, g, threshold):
        s = path[-1]
        f = g + h(s)
        if f > threshold:
            return f                   # عدّينا الحد، نرجع بـ f كحد جديد مقترح
        nodes[0] = nodes[0] + 1
        if s == GOAL:
            return True
        minimum = 999999
        for n in neighbors(s):
            if n not in path:
                path.append(n)
                result = search(path, g + 1, threshold)
                if result is True:
                    return True
                if result < minimum:
                    minimum = result
                path.pop()
        return minimum

    threshold = h(start)
    path = [start]
    while True:
        result = search(path, 0, threshold)
        if result is True:
            return path, nodes[0]
        if result == 999999:
            return fail(nodes[0])
        threshold = result
