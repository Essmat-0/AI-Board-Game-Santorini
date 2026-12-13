import tkinter as tk
from tkinter import ttk
from core.game import BOARD_SIZE

BACKGROUND = "#1e2a38"
PANEL = "#2b2b2b"
HEADING = "#333333"
SELECTED = "#505050"
TEXT = "white"

COLUMNS = [
    ("number", "#", 40),
    ("player", "Player", 60),
    ("agent", "Agent", 100),
    ("depth", "Depth", 60),
    ("ordering", "Ordering", 80),
    ("heuristic", "Heuristic", 80),
    ("nodes", "Nodes", 90),
    ("seconds", "Time (s)", 90),
    ("speed", "Nodes/s", 100),
    ("move", "Move", 220),
]

def cell_name(cell):
    return "ABCDE"[cell % BOARD_SIZE] + str(cell // BOARD_SIZE + 1)

def describe_move(move):
    text = f"w{move.worker} → {cell_name(move.destination)}"
    if move.build == -1:
        return text + " (win)"
    return text + f", build {cell_name(move.build)}"

def summarize(stats):
    parts = []
    for player in (0, 1):
        rows = [row for row in stats if row[1] == player]
        if not rows:
            continue
        nodes = sum(row[5] for row in rows)
        seconds = sum(row[6] for row in rows)
        parts.append(f"Player {player} | moves {len(rows)} | nodes {nodes} "
                     f"({nodes // len(rows)}/move) | time {seconds:.2f}s")
    return "     ".join(parts)


class StatsPanel:
    def __init__(self, parent):
        style = ttk.Style()
        style.configure("Treeview", background=PANEL, fieldbackground=PANEL,
                        foreground=TEXT, rowheight=28, borderwidth=0,
                        font=("Consolas", 10))
        style.configure("Treeview.Heading", background=HEADING, foreground=TEXT,
                        borderwidth=0, font=("Consolas", 10, "bold"))
        style.map("Treeview", background=[("selected", SELECTED)],
                  foreground=[("selected", TEXT)])
        style.map("Treeview.Heading", background=[("active", SELECTED)])
        style.configure("Vertical.TScrollbar", background=HEADING,
                        troughcolor=BACKGROUND, arrowcolor=TEXT,
                        bordercolor=BACKGROUND)

        self.frame = tk.Frame(parent, bg=BACKGROUND)
        self.frame.pack(fill="both", expand=True)
        self.summary = tk.Label(self.frame, text="", anchor="w", font=("Consolas", 11),
                                bg=BACKGROUND, fg=TEXT)
        self.summary.pack(side="bottom", fill="x")

        ids = [column[0] for column in COLUMNS]
        self.table = ttk.Treeview(self.frame, columns=ids, show="headings", height=8)
        for column_id, heading, width in COLUMNS:
            self.table.heading(column_id, text=heading)
            self.table.column(column_id, width=width, anchor="center")
        scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.shown = 0

    def format_row(self, row):
        number, player, agent, depth, ordering, nodes, seconds, move, heuristic = row
        speed = int(nodes / seconds) if seconds > 0 else 0
        if ordering == "-":
            ordering_text = "-"
        else:
            ordering_text = "on" if ordering else "off"
        return (number, player, agent, depth, ordering_text, heuristic,
                nodes, f"{seconds:.3f}", speed, describe_move(move))

    def refresh(self, stats):
        if len(stats) == self.shown:
            return
        if len(stats) < self.shown:
            self.table.delete(*self.table.get_children())
            self.shown = 0
        for row in stats[self.shown:]:
            item = self.table.insert("", "end", values=self.format_row(row))
            self.table.see(item)
        self.shown = len(stats)
        self.summary.config(text=summarize(stats))