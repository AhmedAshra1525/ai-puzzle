# المشكلة نفسها والأدوات المساعدة اللي كل الـ algorithms بتستخدمها


START = (1, 2, 0, 4, 8, 3, 7, 6, 5)      # 0 = الخانة الفاضية (بتتطبع "_")
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

GOAL_POS = {v: (i // 3, i % 3) for i, v in enumerate(GOAL)}


def neighbors(state):
    """كل الحالات اللي نقدر نوصلها بحركة واحدة."""
    i = state.index(0)
    r, c = divmod(i, 3)
    result = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            s = list(state)
            s[i], s[j] = s[j], s[i]
            result.append(tuple(s))
    return result


def manhattan(state):
    total = 0
    for i, v in enumerate(state):
        if v != 0:
            gr, gc = GOAL_POS[v]
            total += abs(i // 3 - gr) + abs(i % 3 - gc)
    return total


def misplaced(state):
    return sum(1 for i, v in enumerate(state) if v != 0 and v != GOAL[i])


def build_path(parent, state):
    path = [state]
    while parent[state] is not None:
        state = parent[state]
        path.append(state)
    path.reverse()
    return path


def is_solvable(state):
    tiles = [x for x in state if x != 0]
    inv = sum(1 for i in range(len(tiles)) for j in range(i + 1, len(tiles))
              if tiles[i] > tiles[j])
    return inv % 2 == 0


def fail(nodes):
    return None, nodes
