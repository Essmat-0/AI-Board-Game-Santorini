import tkinter as tk
from gui.board_view import draw_board, draw_placement, screen_to_cell, draw_highlights
from gui.move_selector import MoveSelector
from gui.stats_panel import StatsPanel
from core.game import PLACEMENT_ORDER

TICK_MS = 50

class GameWindow:
    def __init__(self, game_loop, root, on_menu):
        self.game_loop = game_loop
        self.on_menu = on_menu
        self.after_id = None
        self.feedback = ""
        self.feedback_job = None
        self.window = root
        self.window.title("Santorini")
        self.canvas = tk.Canvas(self.window, width=1000, height=650, bg="#1e2a38")
        self.canvas.pack()
        self.stats_panel = StatsPanel(self.window)
        self.canvas.bind("<Button-1>", self.on_click)#call on_click m3 kol left click
        self.window.bind("<r>", self.restart)
        self.window.bind("<Escape>", self.cancel_selection)
        self.window.bind("<m>", self.back_to_menu)
        self.selector = MoveSelector()
        self.last_drawn = None
        self.update()

    def update(self):
        self.game_loop.tick() #call tick(), check controller/game_loop.py for more context (betnady 3la poll() / aw bt3ml start lel AiWorker thread)
        self.stats_panel.refresh(self.game_loop.stats)
        snapshot = self.take_snapshot()
        if snapshot != self.last_drawn:
            self.redraw()
            self.last_drawn = snapshot
        self.after_id = self.window.after(TICK_MS, self.update) #call update every 50ms
   
    #return kol el 7agat elli btt8yer fe el screen (el workers, el text, el phase, etc)
    def take_snapshot(self):
        loop = self.game_loop
        state = loop.state
        board = None
        if state is not None:
            board = (tuple(state.heights), tuple(state.occupancy))
        return (loop.phase, tuple(loop.taken), board, self.selector.worker, self.selector.destination, self.status_text())
   
    #the draw logic
    def redraw(self):
        if self.game_loop.state is not None: #check en feeh state
            draw_board(self.canvas, self.game_loop.state) #draw board (shar7a nafsha)
            self.draw_hints()
        elif self.game_loop.phase == "placement": #lw we are in placement phase then run placement method first
            draw_placement(self.canvas, self.game_loop.taken)
        self.canvas.create_text(500, 30, text=self.status_text(), fill="#e0e0e0",font=("Georgia", 22, "bold"))
        
        
    def on_click(self, event):
        cell = screen_to_cell(event.x, event.y) #pixed -> cell number
        if cell is None: #none lw el human das barra el board
            return
        loop = self.game_loop
        if loop.phase == "placement":
            turn = PLACEMENT_ORDER[len(loop.taken)]
            if loop.seats[turn] is not None: #AI is placing
                self.show_feedback("Wait for the AI to place")
                return
            if not loop.human_place(cell):
                self.show_feedback("That cell is already taken")
            else:
                self.clear_feedback()
        elif loop.phase == "play": #lw fe le play phase
            state = loop.state
            if loop.seats[state.turn] is not None: #lw its ai turn, 3shan None = human turn, check game_loop.py for more context
                self.show_feedback("Wait for the AI to move")
                return
            before = (self.selector.worker, self.selector.destination)
            move = self.selector.click(state, cell) #store el move
            if move is not None: #lw click() returned move f3lan msh None: 
                if not loop.human_move(move): #apply el move to the game
                    self.show_feedback("Illegal move")
                else:
                    self.clear_feedback()
            elif (self.selector.worker, self.selector.destination) == before:
                #click made no progress: wrong worker / destination / build cell
                if self.selector.worker is None:
                    self.show_feedback("Click one of your workers")
                elif self.selector.destination is None:
                    self.show_feedback("Click a highlighted destination")
                else:
                    self.show_feedback("Click a highlighted build cell")

    def show_feedback(self, text):
        self.feedback = text
        if self.feedback_job is not None:
            self.window.after_cancel(self.feedback_job)
        self.feedback_job = self.window.after(1500, self.hide_feedback)

    def hide_feedback(self):
        self.feedback = ""
        self.feedback_job = None

    def clear_feedback(self):
        if self.feedback_job is not None:
            self.window.after_cancel(self.feedback_job)
            self.feedback_job = None
        self.feedback = ""

    def restart(self, event):
        self.clear_feedback()
        self.game_loop.new_game()
        self.selector.reset()
        
    def back_to_menu(self, event):
        self.clear_feedback()
        self.window.after_cancel(self.after_id)
        self.game_loop.worker.cancel()
        for key in ("<r>", "<Escape>", "<m>"):
            self.window.unbind(key)
        self.canvas.destroy()
        self.stats_panel.frame.destroy()
        self.on_menu()

    def cancel_selection(self, event):
        self.selector.reset()
    
    def status_text(self):
        loop = self.game_loop
        if self.feedback:
            return self.feedback
        if loop.seats.count(None) != 1:
            if loop.phase == "placement":
                if loop.random_placement:
                    return "Random placement .."
                return f"Player {'AB'[PLACEMENT_ORDER[len(loop.taken)]]} is placing .."
            if loop.phase == "play":
                return f"Player {'AB'[loop.state.turn]}'s move"
            return f"Player {'AB'[loop.state.get_winner()]} wins!"
        human = loop.seats.index(None)
        if loop.phase == "placement":
            turn = PLACEMENT_ORDER[len(loop.taken)]
            return "Place your worker" if turn == human else "AI is placing .."
        if loop.phase == "play":
            return "Your move" if loop.state.turn == human else "AI is thinking .."
        return "You win!" if loop.state.get_winner() == human else "AI wins!"
    
    def draw_hints(self):
        loop=self.game_loop
        state = loop.state
        if loop.phase != "play" or loop.seats[state.turn] is not None: #lw ana fe el placement phase aw el door 3la el AI, return
            return
        options, chosen = self.selector.highlights(state)
        draw_highlights(self.canvas, state, options, chosen)

    #deleted run() method, since main.py will now start the loop