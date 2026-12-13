import random
import time
from core.game import legal_placements
from ai.minimax import find_best_move, find_best_move_plain
from ai.evaluation import CENTER_VALUES

class Agent:
    def __init__(self, name):
        self.name = name
        self.nodes = 0
        self.last_nodes = 0 #nodes counts all nodes el ai 3adda 3leeha mn awl el game, last nodes bt3d only el nodes visited in a specific move (last move)
        self.last_time = 0.0 #nafs el kalam, fe tests/benchmark e7na bnshoof el time kollo, bas hena last_time benshoof el time elli consumed in the very last move only

    def choose_placement(self, taken_cells):
        raise NotImplementedError

    def choose_move(self, state):
        raise NotImplementedError

class RandomAgent(Agent):
    def __init__(self,seed):
        super().__init__("Random")
        self.seed = seed
        self.rng = random.Random(seed) #same seed gives same game, 3shan easier debugging

    def choose_placement(self, taken_cells):
        return self.rng.choice(legal_placements(taken_cells))#shoof el free cells w e5tar wa7da (random)

    def choose_move(self, state):
        return self.rng.choice(state.moves()) #shoof el legal moves w e5tar wa7da random

class AlphaBetaAgent(Agent):
    def __init__(self, depth, move_ordering=False, heuristic="H1"): 
        #move ordering hadfha enha t3ml sort lel moves before ai starts exploring them
        #bt5ly el moves elli "more promising" tb2a fel awl, to make alpha-beta prune it 3la tool
        super().__init__("AlphaBeta")
        self.depth = depth                              
        self.move_ordering = move_ordering 
        self.heuristic = heuristic

    def choose_placement(self, taken_cells): #e5tar el free cell with highest CENTER VALUE, 3shan yb2a 3ndk more control 3la el board
        free_cells = legal_placements(taken_cells)
        return max(free_cells, key=lambda cell: CENTER_VALUES[cell]) #hat el max between el free cells (a3la center value elli hya = 2) check ai/evalute.py for more context

    def choose_move(self, state):
        board = state.copy() #copy 3shan el real board never get touched 
        start = time.perf_counter()
        move, nodes = find_best_move(board, self.depth, self.move_ordering, self.heuristic) #move = best_move, nodes = counter, check ai/minimax.py for more context
        self.last_time = time.perf_counter() - start
        self.last_nodes = nodes
        self.nodes += nodes
        return move

class MinimaxAgent(Agent):
    def __init__(self, depth, heuristic="H1"):
        super().__init__("Minimax")
        self.depth = depth
        self.heuristic = heuristic

    def choose_placement(self, taken_cells):
        free_cells = legal_placements(taken_cells)
        return max(free_cells, key=lambda cell: CENTER_VALUES[cell])

    def choose_move(self, state):
        board = state.copy()
        start = time.perf_counter()
        move, nodes = find_best_move_plain(board, self.depth, self.heuristic)
        self.last_time = time.perf_counter() - start
        self.last_nodes = nodes
        self.nodes += nodes
        return move
       

def make_agent(kind, depth, ordering, heuristic="H1"):
    if kind == "Human":
        return None
    if kind == "Random":
        return RandomAgent(random.randint(0,10000))
    if kind == "Minimax":
        return MinimaxAgent(depth, heuristic)
    return AlphaBetaAgent(depth, ordering, heuristic)