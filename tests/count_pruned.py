from tests.benchmark import make_position
from ai.minimax import minimax

POSITIONS = [("opening", 0), ("early middle", 6), ("late middle", 16)]
DEPTHS = [1, 2, 3, 4]
HEURISTICS = ["H1", "H2"]

def count(random_moves, depth, ordering, heuristic):
    state = make_position(random_moves, seed=1)
    counter = [0, 0]
    minimax(state, depth, state.turn, float("-inf"), float("inf"), counter, ordering, heuristic)
    return counter

def run():
    for heuristic in HEURISTICS:
        for name, random_moves in POSITIONS:
            for depth in DEPTHS:
                nodes_off, pruned_off = count(random_moves, depth, False, heuristic)
                nodes_on, pruned_on = count(random_moves, depth, True, heuristic)
                print(f"{heuristic} {name:14} depth {depth}: off {nodes_off:>8} nodes {pruned_off:>8} pruned | "
                      f"on {nodes_on:>8} nodes {pruned_on:>8} pruned")
                
if __name__ == "__main__":
    run()