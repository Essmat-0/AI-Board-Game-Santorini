import random
import tkinter as tk
from ai.agents import make_agent
from controller.game_loop import GameLoop
from gui.start_screen import StartScreen
from gui.window import GameWindow

root = tk.Tk()
root.title("Santorini")
root.geometry("1000x650")

def launch(choices):
    seats = [make_agent(*choice) for choice in choices]
    random.shuffle(seats)
    GameWindow(GameLoop(seats), root, show_menu)

def show_menu():
    StartScreen(root, launch)

show_menu()
root.mainloop()