# أبسط GUI: اختار algorithm، دوس Run، شوف البورد والنتيجة
import time
import tkinter as tk
from tkinter import ttk

from astar import astar
from bfs import bfs
from dfs import dfs
from greedy import greedy
from main import START
from ucs import ucs

ALGORITHMS = [
    ("BFS", bfs),
    ("DFS", dfs),
    ("UCS", ucs),
    ("Greedy", greedy),
    ("A*", astar),
]

window = tk.Tk()
window.title("Ai Puzzle")

# البورد: 9 مربعات
tiles = []
for i in range(9):
    tile = tk.Label(window, width=5, height=2, font=("Arial", 24, "bold"),
                    bg="white", relief="solid")
    tile.grid(row=i // 3, column=i % 3, padx=3, pady=3)
    tiles.append(tile)


def show(state):
    for i in range(9):
        if state[i] == 0:
            tiles[i].config(text="", bg="#dbe4f0")
        else:
            tiles[i].config(text=state[i], bg="white")


# قائمة اختيار الـ algorithm
names = []
for algo in ALGORITHMS:
    names.append(algo[0])
choice = ttk.Combobox(window, values=names, state="readonly", width=25)
choice.current(4)                      # A* هو الاختيار الأول
choice.grid(row=3, column=0, columnspan=3, pady=8)

result = tk.Label(window, text="Choose an algorithm, then press Run")
result.grid(row=5, column=0, columnspan=3, pady=8)


def run_one(name, func):
    start_time = time.time()
    path, nodes = func(START)
    seconds = time.time() - start_time
    moves = len(path) - 1
    result.config(text=name + ": " + str(nodes) + " nodes, "
                  + str(moves) + " moves, " + str(round(seconds, 4)) + " s")
    return path


def animate(path, step=0):
    if step < len(path):
        show(path[step])
        window.after(350, animate, path, step + 1)


def run_selected():
    algo = ALGORITHMS[choice.current()]
    path = run_one(algo[0], algo[1])
    animate(path)


def run_all():
    for algo in ALGORITHMS:
        run_one(algo[0], algo[1])
        window.update()
    result.config(text="Done. All 5 algorithms finished.")


def reset():
    show(START)
    result.config(text="Choose an algorithm, then press Run")


tk.Button(window, text="Run Selected", command=run_selected).grid(row=4, column=0)
tk.Button(window, text="Run All", command=run_all).grid(row=4, column=1)
tk.Button(window, text="Reset", command=reset).grid(row=4, column=2)

show(START)
window.mainloop()
