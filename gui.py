import time
import tkinter as tk

from astar import astar
from bfs import bfs
from dfs import dfs
from greedy import greedy
from main import START
from ucs import ucs

ALGORITHMS = [("BFS", bfs), ("DFS", dfs), ("UCS", ucs),
              ("Greedy", greedy), ("A*", astar)]

window = tk.Tk()
window.title("Ai Puzzle")

tiles = []
for i in range(9):
    tile = tk.Label(window, width=5, height=2, font=("Arial", 24, "bold"),
                    bg="white", relief="solid")
    tile.grid(row=i // 3, column=i % 3, padx=3, pady=3)
    tiles.append(tile)

result = tk.Label(window, text="Press any algorithm")
result.grid(row=4, column=0, columnspan=3, pady=8)

def show(state):
    for i in range(9):
        tiles[i].config(text=state[i] or "",
                        bg="#dbe4f0" if state[i] == 0 else "white")

def animate(path, step=0):
    if step < len(path):
        show(path[step])
        window.after(350, animate, path, step + 1)

def run(name, func):
    t = time.time()
    path, nodes = func(START)
    result.config(text=f"{name}: {nodes} nodes, {len(path) - 1} moves, "
                       f"{round(time.time() - t, 4)} s")
    animate(path)

buttons = tk.Frame(window)
buttons.grid(row=3, column=0, columnspan=3)
for name, func in ALGORITHMS:
    tk.Button(buttons, text=name,
              command=lambda n=name, f=func: run(n, f)).pack(side="left", padx=2)
tk.Button(buttons, text="Reset",
          command=lambda: show(START)).pack(side="left", padx=2)

show(START)
window.mainloop()
