import tkinter as tk
from tkinter import ttk
from ai.agents import make_agent
from controller.game_loop import GameLoop
from gui.start_screen import StartScreen
from gui.window import GameWindow

root = tk.Tk()
ttk.Style().theme_use("clam")
root.title("Santorini")
root.geometry("1280x960")

def launch(choices):
    seats = [make_agent(*choice) for choice in choices]
    GameWindow(GameLoop(seats), root, show_menu)

def show_menu():
    StartScreen(root, launch)

show_menu()
root.mainloop()