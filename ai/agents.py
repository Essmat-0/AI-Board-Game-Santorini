import random
from core.game import legal_placements


class Agent:
    def __init__(self, name):
        self.name = name
        self.nodes = 0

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
    