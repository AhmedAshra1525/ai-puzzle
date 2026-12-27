# المشكلة نفسها والأدوات المساعدة اللي كل الـ algorithms بتستخدمها

START = (1, 2, 0, 4, 8, 3, 7, 6, 5)      # 0 = الخانة الفاضية
GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# مكان كل رقم في الهدف: GOAL_POS[رقم] = (صف، عمود)
GOAL_POS = {}
for i in range(9):
    GOAL_POS[GOAL[i]] = (i // 3, i % 3)


def neighbors(state):
    # كل الحالات اللي نقدر نوصلها بحركة واحدة للخانة الفاضية
    i = state.index(0)
    row = i // 3
    col = i % 3
    result = []
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]   # فوق، تحت، شمال، يمين
    for move in moves:
        new_row = row + move[0]
        new_col = col + move[1]
        if 0 <= new_row < 3 and 0 <= new_col < 3:
            j = new_row * 3 + new_col
            s = list(state)
            s[i], s[j] = s[j], s[i]
            result.append(tuple(s))
    return result


def manhattan(state):
    # مجموع مسافة كل رقم عن مكانه الصح
    total = 0
    for i in range(9):
        value = state[i]
        if value != 0:
            goal_row, goal_col = GOAL_POS[value]
            total = total + abs(i // 3 - goal_row) + abs(i % 3 - goal_col)
    return total


def misplaced(state):
    # عدد الأرقام اللي مش في مكانها
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != GOAL[i]:
            count = count + 1
    return count


def build_path(parent, state):
    # بنمشي ورا الـ parent من الهدف لحد البداية، وبعدين نعكس
    path = [state]
    while parent[state] is not None:
        state = parent[state]
        path.append(state)
    path.reverse()
    return path


def is_solvable(state):
    # بنعدّ الـ inversions: لو العدد زوجي يبقى ليها حل
    tiles = []
    for value in state:
        if value != 0:
            tiles.append(value)
    inversions = 0
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            if tiles[i] > tiles[j]:
                inversions = inversions + 1
    return inversions % 2 == 0


def fail(nodes):
    return None, nodes
