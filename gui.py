import time
import tkinter as tk
from tkinter import ttk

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

def show(state):
    for i in range(9):
        tiles[i].config(text=state[i] or "",
                        bg="#dbe4f0" if state[i] == 0 else "white")

choice = ttk.Combobox(window, values=[a[0] for a in ALGORITHMS],
                      state="readonly", width=25)
choice.current(4)
choice.grid(row=3, column=0, columnspan=3, pady=8)

result = tk.Label(window, text="Choose an algorithm, then press Run")
result.grid(row=5, column=0, columnspan=3, pady=8)

def run_one(name, func):
    t = time.time()
    path, nodes = func(START)
    result.config(text=f"{name}: {nodes} nodes, {len(path) - 1} moves, "
                       f"{round(time.time() - t, 4)} s")
    return path

def animate(path, step=0):
    if step < len(path):
        show(path[step])
        window.after(350, animate, path, step + 1)

def run_selected():
    name, func = ALGORITHMS[choice.current()]
    animate(run_one(name, func))

def run_all():
    for name, func in ALGORITHMS:
        run_one(name, func)
        window.update()
    result.config(text="Done. All 5 algorithms finished.")

def reset():
    show(START)
    result.config(text="Choose an algorithm, then press Run")

for col, (text, command) in enumerate([("Run Selected", run_selected),
                                       ("Run All", run_all),
                                       ("Reset", reset)]):
    tk.Button(window, text=text, command=command).grid(row=4, column=col)

show(START)
window.mainloop()
