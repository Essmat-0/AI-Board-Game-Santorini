import tkinter as tk
from gui.board_view import draw_board

TICK_MS = 50

class GameWindow:
    def __init__(self, game_loop):
        self.game_loop = game_loop
        self.window = tk.Tk()
        self.window.title("Santorini")
        self.canvas = tk.Canvas(self.window, width=1000, height=650, bg="#1e2a38")
        self.canvas.pack()
        self.update()

    def update(self):
        self.game_loop.tick() #call tick(), check controller/game_loop.py for more context (betnady 3la poll() / aw bt3ml start lel AiWorker thread)
        if self.game_loop.state is not None: #check en feeh state
            draw_board(self.canvas, self.game_loop.state) #draw board (shar7a nafsha)
        self.window.after(TICK_MS, self.update) #call update every 50ms

    def run(self):
        self.window.mainloop()