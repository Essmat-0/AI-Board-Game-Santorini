import time
from tests.benchmark import make_position
from ai.agents import AlphaBetaAgent

POSITIONS = [("opening", 0), ("early middle", 6), ("late middle", 16)]
DEPTHS = [3,4]

def search(random_moves, depth, ordering):
    state = make_position(random_moves, seed=1)
    agent = AlphaBetaAgent(depth,ordering)
    start = time.perf_counter()
    move = agent.choose_move(state)
    return move, agent.nodes, time.perf_counter() - start


def run():
    for name, random_moves in POSITIONS:
        for depth in DEPTHS:
            move_off, nodes_off, time_off = search(random_moves,depth,False)
            move_on, nodes_on, time_on = search(random_moves,depth, True)
            same = "same move" if move_off == move_on else "different move"
            print(f"{name:14} depth {depth}: off {nodes_off:>8} nodes {time_off:5.2f}s | "
                  f"on {nodes_on:>8} nodes {time_on:5.2f}s | {same}")

if __name__ == "__main__":
    run()