from optimization.tournament import play_game
from ai.agents import AlphaBetaAgent

OPENINGS = 15
DEPTHS = [2, 3]

def play_heuristic_match(depth, openings, ordering=True):
    results = {"H1": 0, "H2": 0, "draw": 0}
    for seed in range(openings):
        for h1_seat in (0, 1): # el H1 marra player0 w marra player1
            agents = [None, None]
            agents[h1_seat] = AlphaBetaAgent(depth, ordering, "H1")
            agents[1 - h1_seat] = AlphaBetaAgent(depth, ordering, "H2")
            winner = play_game(agents, seed)
            if winner == -1:
                results["draw"] += 1
            elif winner == h1_seat:
                results["H1"] += 1
            else:
                results["H2"] += 1
    return results

if __name__ == "__main__":
    for depth in DEPTHS:
        results = play_heuristic_match(depth, OPENINGS)
        print(f"depth {depth}: {results}", flush=True)