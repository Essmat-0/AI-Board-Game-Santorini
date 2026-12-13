from tests.benchmark import make_position
from ai.agents import MinimaxAgent, AlphaBetaAgent

POSITIONS = [("opening", 0), ("early middle", 6), ("late middle", 16)]
DEPTHS = [2, 3]
HEURISTICS = ["H1", "H2"]

def run():
    for heuristic in HEURISTICS:
        for name, random_moves in POSITIONS:
            for depth in DEPTHS:
                state = make_position(random_moves, seed=1)
                plain = MinimaxAgent(depth, heuristic)
                pruned = AlphaBetaAgent(depth, False, heuristic)
                move_plain = plain.choose_move(state)
                move_pruned = pruned.choose_move(state)
                same = "same move" if move_plain == move_pruned else "DIFFERENT MOVE"
                print(f"{heuristic} {name:14} depth {depth}: minimax {plain.nodes:>8} nodes, "
                      f"alpha-beta {pruned.nodes:>7} nodes, {same}")

if __name__ == "__main__":
    run()