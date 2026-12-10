from controller.game_loop import GameLoop
from ai.agents import AlphaBetaAgent
from gui.window import GameWindow

game_loop = GameLoop([AlphaBetaAgent(3), AlphaBetaAgent(4)])
GameWindow(game_loop).run()