import random

from problem import GOAL, fail, manhattan


def apply_move(state, m):
    i = state.index(0)
    r, c = divmod(i, 3)
    dr, dc = ((-1, 0), (1, 0), (0, -1), (0, 1))[m]
    nr, nc = r + dr, c + dc
    if not (0 <= nr < 3 and 0 <= nc < 3):
        return None
    j = nr * 3 + nc
    s = list(state)
    s[i], s[j] = s[j], s[i]
    return tuple(s)


def run_chromosome(start, chrom):
    """بينفذ الحركات، وبيرجع (المسار, أحسن مسافة وصلها للهدف)."""
    s = start
    path = [s]
    best_h = manhattan(s)
    best_len = 0
    for m in chrom:
        n = apply_move(s, m)
        if n is None:
            continue
        s = n
        path.append(s)
        h = manhattan(s)
        if h < best_h:
            best_h, best_len = h, len(path) - 1
        if s == GOAL:
            return path, 0, len(path) - 1
    return path, best_h, best_len


def genetic(start, pop_size=300, length=40, generations=500, seed=7):
    rng = random.Random(seed)
    population = [[rng.randrange(4) for _ in range(length)] for _ in range(pop_size)]
    nodes = 0

    for _ in range(generations):
        scored = []
        for chrom in population:
            path, h, best_len = run_chromosome(start, chrom)
            nodes += 1
            if h == 0:
                return path, nodes
            scored.append((h + 0.01 * best_len, chrom))
        scored.sort(key=lambda x: x[0])

        elite = [c for _, c in scored[: pop_size // 10]]
        new_pop = [c[:] for c in elite]
        while len(new_pop) < pop_size:
            # tournament selection
            p1 = min(rng.sample(scored, 5), key=lambda x: x[0])[1]
            p2 = min(rng.sample(scored, 5), key=lambda x: x[0])[1]
            cut = rng.randrange(1, length)
            child = p1[:cut] + p2[cut:]
            for k in range(length):
                if rng.random() < 0.05:
                    child[k] = rng.randrange(4)
            new_pop.append(child)
        population = new_pop
    return fail(nodes)
