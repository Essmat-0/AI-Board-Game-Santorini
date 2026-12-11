import random
from controller.game_loop import GameLoop
from ai.agents import AlphaBetaAgent
from gui.window import GameWindow

seats = [None, AlphaBetaAgent(2)]
random.shuffle(seats)
game_loop = GameLoop(seats)
GameWindow(game_loop).run()