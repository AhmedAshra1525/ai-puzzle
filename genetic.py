import random

from problem import GOAL, fail, manhattan

MOVES = [(-1, 0), (1, 0), (0, -1), (0, 1)]   # فوق، تحت، شمال، يمين


def apply_move(state, move):
    i = state.index(0)
    row = i // 3
    col = i % 3
    new_row = row + MOVES[move][0]
    new_col = col + MOVES[move][1]
    if not (0 <= new_row < 3 and 0 <= new_col < 3):
        return None                    # الحركة بره البورد
    j = new_row * 3 + new_col
    s = list(state)
    s[i], s[j] = s[j], s[i]
    return tuple(s)


def run_chromosome(start, chromosome):
    # بينفذ الحركات، وبيرجع (المسار، أقرب مسافة للهدف، طول المسار عندها)
    s = start
    path = [s]
    best_h = manhattan(s)
    best_len = 0
    for move in chromosome:
        n = apply_move(s, move)
        if n is None:
            continue
        s = n
        path.append(s)
        h = manhattan(s)
        if h < best_h:
            best_h = h
            best_len = len(path) - 1
        if s == GOAL:
            return path, 0, len(path) - 1
    return path, best_h, best_len


def pick_parent(rng, scored):
    # tournament: نختار 5 عشوائي وناخد أحسنهم
    candidates = rng.sample(scored, 5)
    best = candidates[0]
    for candidate in candidates:
        if candidate[0] < best[0]:
            best = candidate
    return best[1]


def genetic(start, pop_size=300, length=40, generations=500, seed=7):
    rng = random.Random(seed)
    population = []
    for _ in range(pop_size):
        chromosome = []
        for _ in range(length):
            chromosome.append(rng.randrange(4))
        population.append(chromosome)
    nodes = 0

    for generation in range(generations):
        scored = []
        for chromosome in population:
            path, h, best_len = run_chromosome(start, chromosome)
            nodes = nodes + 1
            if h == 0:
                return path, nodes
            score = h + 0.01 * best_len
            scored.append((score, chromosome))
        scored.sort(key=lambda item: item[0])

        # أحسن 10% بيعدّوا للجيل اللي بعده زي ما هما
        new_population = []
        for i in range(pop_size // 10):
            new_population.append(scored[i][1][:])

        while len(new_population) < pop_size:
            parent1 = pick_parent(rng, scored)
            parent2 = pick_parent(rng, scored)
            cut = rng.randrange(1, length)
            child = parent1[:cut] + parent2[cut:]     # crossover
            for k in range(length):
                if rng.random() < 0.05:               # mutation
                    child[k] = rng.randrange(4)
            new_population.append(child)
        population = new_population
    return fail(nodes)
