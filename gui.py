# Simple GUI: choose an algorithm, run it, watch the board, see results.
import time
import tkinter as tk
from tkinter import ttk

from main import ALGORITHMS
from problem import GOAL, START

BG, TILE, EMPTY, BLUE = "#eef2f7", "white", "#dbe4f0", "#4a90d9"
window = tk.Tk()
window.title("Ai Puzzle")
window.configure(bg=BG)
window.resizable(False, False)

tk.Label(window, text="Ai Puzzle", font=("Segoe UI", 20, "bold"),
         bg=BG, fg="#243447").grid(row=0, column=0, columnspan=2, pady=10)
info = tk.Label(window, text="Choose an algorithm, then press Run",
                bg=BG, fg="#5a6b82", font=("Segoe UI", 11))
info.grid(row=1, column=0, columnspan=2)

board = tk.Frame(window, bg=BG)
board.grid(row=2, column=0, padx=16, pady=12, sticky="n")
tiles = []
for i in range(9):
    tile = tk.Label(board, width=5, height=2, bg=TILE, fg="#243447",
                    font=("Segoe UI", 24, "bold"))
    tile.grid(row=i // 3, column=i % 3, padx=4, pady=4)
    tiles.append(tile)

side = tk.Frame(window, bg=BG)
side.grid(row=2, column=1, padx=(0, 16), pady=12, sticky="n")
names = [name for _, name, _ in ALGORITHMS]
choice = ttk.Combobox(side, values=names, state="readonly", width=24,
                      font=("Segoe UI", 11))
choice.current(7)
choice.pack()

results = tk.Text(window, width=78, height=13, font=("Consolas", 10))
results.grid(row=3, column=0, columnspan=2, padx=16, pady=(0, 16))


def show(state):
    for tile, value in zip(tiles, state):
        tile.config(text="" if value == 0 else value,
                    bg=EMPTY if value == 0 else TILE)


def solve(name, func):
    start = time.perf_counter()
    path, nodes = func(START)
    elapsed = time.perf_counter() - start
    moves = len(path) - 1 if path else "-"
    results.insert(tk.END, f"{name:<22} nodes={nodes:<8} "
                           f"moves={moves:<8} time={elapsed:.4f}s\n")
    results.see(tk.END)
    return path, nodes, moves, elapsed


def animate(path, step=0):
    stride = max(1, len(path) // 60)
    frames = path[::stride] + ([path[-1]] if path[-1] not in path[::stride] else [])
    if step < len(frames):
        show(frames[step])
        window.after(350, animate, path, step + 1)


def run_selected():
    _, name, func = ALGORITHMS[choice.current()]
    info.config(text=f"Running {name} ...")
    window.update()
    path, nodes, moves, elapsed = solve(name, func)
    info.config(text=f"{name}: {nodes} nodes, {moves} moves, {elapsed:.4f} s")
    if path:
        animate(path)


def run_all():
    results.delete("1.0", tk.END)
    for _, name, func in ALGORITHMS:
        info.config(text=f"Running {name} ...")
        window.update()
        solve(name, func)
    info.config(text="Done. All algorithms finished.")
    show(GOAL)


def reset():
    show(START)
    info.config(text="Choose an algorithm, then press Run")


for text, command in [("Run Selected", run_selected),
                      ("Run All", run_all), ("Reset", reset)]:
    tk.Button(side, text=text, command=command, width=24, bg=BLUE, fg="white",
              font=("Segoe UI", 11, "bold"), relief="flat", pady=5).pack(pady=(8, 0))

show(START)
window.mainloop()
