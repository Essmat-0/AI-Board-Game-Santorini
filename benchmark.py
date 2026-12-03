import time
import random
from core.game import State
from ai.minimax import find_best_move

def time_search(state,depth):
    start = time.perf_counter()
    find_best_move(state,depth)
    return time.perf_counter() - start

def make_position(random_moves, seed):
    rng = random.Random(seed)
    state = State()
    for _ in range(random_moves):
        if state.winner != -1:
            break
        moves = state.moves()
        if not moves:
            break
        state.make(rng.choice(moves))
    return state

POSITIONS = [("opening", 0), ("early middle", 6), ("late middle", 16)]
DEPTHS = [2, 3, 4] # 4 is the max we can go without adjusting other files
TIME_LIMIT = 10


def run_benchmark():
    for name, random_moves in POSITIONS:
        state = make_position(random_moves, seed=1)
        for depth in DEPTHS:
            seconds = time_search(state, depth)
            print(f"{name:14} depth {depth}: {seconds:.2f}s", flush=True)
            if seconds > TIME_LIMIT:
                break


if __name__ == "__main__":
    run_benchmark()