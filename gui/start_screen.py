import tkinter as tk
from tkinter import ttk

KINDS = ["Human", "Random", "Minimax", "Alpha-Beta"]
BACKGROUND = "#1e2a38"
TEXT = "#e0e0e0"

class StartScreen:
    def __init__(self, root, on_start):
        self.root = root
        self.on_start = on_start
        self.frame = tk.Frame(root, bg=BACKGROUND) #same screen as game, bas frame overlay 3la el game screen, lama a3oz a2fl el menu, h3ml frame.destroy()
        self.frame.pack(fill="both", expand=True)
        self.seats = [] #hold el agents, index 0 for player A, index 1 for player b

        tk.Label(self.frame, text="Santorini", bg=BACKGROUND, fg=TEXT,
                 font=("Georgia", 36, "bold")).pack(pady=40)

        #default values
        self.add_seat("Player A", "Human")
        self.add_seat("Player B", "Alpha-Beta")

        tk.Button(self.frame, text="Start", font=("Georgia", 16),
                  command=self.start).pack(pady=40)

    #b3ml dropdown 3shan el user y5tar el agent, depth, check move ordering
    def add_seat(self, name, default):
        row = tk.Frame(self.frame, bg=BACKGROUND)
        row.pack(pady=10)
        tk.Label(row, text=name, width=10, bg=BACKGROUND, fg=TEXT,font=("Georgia", 16)).pack(side="left")

        kind = tk.StringVar(value=default)
        depth = tk.StringVar(value="3")
        ordering = tk.BooleanVar(value=False)
        heuristic = tk.StringVar(value="H1")
        kind_box = ttk.Combobox(row, textvariable=kind, values=KINDS,state="readonly", width=12)
        kind_box.pack(side="left")

        tk.Label(row, text="Depth", bg=BACKGROUND, fg=TEXT,
                 font=("Georgia", 14)).pack(side="left", padx=(20, 5))
        depth_box = ttk.Combobox(row, textvariable=depth, values=["1", "2", "3", "4"],state="readonly", width=3)
        depth_box.pack(side="left")

        tk.Label(row, text="Heuristic", bg=BACKGROUND, fg=TEXT,
                 font=("Georgia", 14)).pack(side="left", padx=(20, 5))
        heuristic_box = ttk.Combobox(row, textvariable=heuristic, values=["H1", "H2"],state="readonly", width=3)
        heuristic_box.pack(side="left")
        
        order_box = tk.Checkbutton(row, text="Move ordering", variable=ordering,bg=BACKGROUND, fg=TEXT, selectcolor=BACKGROUND,activebackground=BACKGROUND, activeforeground=TEXT,disabledforeground="#6b7683", font=("Georgia", 14))
        order_box.pack(side="left", padx=20)

        #refresh runs on every dropdown change
        def refresh(event=None):
            searches = kind.get() in ("Minimax", "Alpha-Beta")
            depth_box.config(state="readonly" if searches else "disabled")
            heuristic_box.config(state="readonly" if searches else "disabled")
            order_box.config(state="normal" if kind.get() == "Alpha-Beta" else "disabled")

        kind_box.bind("<<ComboboxSelected>>", refresh)
        refresh()
        self.seats.append((kind, depth, ordering, heuristic))

    def start(self):
        choices = []
        for kind, depth, ordering, heuristic in self.seats:
            choices.append((kind.get(), int(depth.get()), ordering.get(), heuristic.get()))
        self.frame.destroy()
        self.on_start(choices)