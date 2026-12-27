# Ai Puzzle

8-puzzle solved with 11 search algorithms: BFS, DFS, UCS, DLS, IDS,
Greedy (Manhattan / Misplaced), A* (Manhattan / Misplaced),
IDA* (Manhattan) and a Genetic Algorithm.

Start state: `1 2 _ / 4 8 3 / 7 6 5`
Goal state: `1 2 3 / 4 5 6 / 7 8 _`

## Files

- `problem.py` - the problem and shared helpers
- `bfs.py`, `dfs.py`, `ucs.py`, `dls.py`, `ids.py` - uninformed search
- `greedy.py`, `astar.py`, `ida_star.py` - informed search
- `genetic.py` - genetic algorithm
- `gui.py` - the GUI (choose an algorithm, watch the steps, compare results)
- `main.py` - console version, prints the A* steps and the results table
- `index.html` - the same GUI as a web page (GitHub Pages)

## Run

```
py gui.py
```

Console version:

```
py main.py
```

## Website

https://ahmedashra1525.github.io/ai-puzzle/
- `STUDY.md` - دليل المذاكرة: شرح كل خوارزمية وجدول النتائج وأسئلة المناقشة
