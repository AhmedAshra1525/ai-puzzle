# Ai Puzzle

8-puzzle solved with 5 search algorithms: BFS, DFS, UCS, Greedy and A*
(Manhattan heuristic).

Start state: `1 2 _ / 4 8 3 / 7 6 5`
Goal state: `1 2 3 / 4 5 6 / 7 8 _`

## Files

- `problem.py` - the problem and shared helpers
- `bfs.py`, `dfs.py`, `ucs.py` - uninformed search
- `greedy.py`, `astar.py` - informed search
- `gui.py` - the GUI (choose an algorithm, watch the steps)
- `main.py` - console version, prints the A* steps and the results table
- `index.html` - the same GUI as a web page (GitHub Pages)
- `STUDY.md` - دليل المذاكرة: شرح كل خوارزمية وجدول النتائج وأسئلة المناقشة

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
