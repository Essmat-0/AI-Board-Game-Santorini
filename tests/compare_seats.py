"""Minimax vs Alpha-Beta, played once with each seat order.

Both agents use depth 3 with move ordering off (and the same heuristic), so they
choose the same moves. The same 10 openings (seeds 0 to 9) are replayed with the
seats swapped, so the only thing that changes between the two 10-game sets is
the seat position. This makes it possible to see whether Player 0 / Player 1
has an advantage.

Run from the project root:

    python -m tests.compare_seats

Set HEURISTIC to "H2" to run the same test with the newer heuristic.
"""

import random
from core.game import PLACEMENT_ORDER, create_state, legal_placements
from ai.agents import MinimaxAgent, AlphaBetaAgent

DEPTH = 3
HEURISTIC = "H1"
GAMES = 10
MAX_TURNS = 300
SEEDS = list(range(GAMES))  # a different opening for every game


def random_opening(seed):
    """Build a state from four random legal placements using this seed."""
    rng = random.Random(seed)
    taken = []
    for _ in PLACEMENT_ORDER:
        taken.append(rng.choice(legal_placements(taken)))
    return create_state(taken), tuple(taken)


def play_game(seed, minimax_seat):
    state, taken = random_opening(seed)
    minimax = MinimaxAgent(DEPTH, HEURISTIC)
    alpha = AlphaBetaAgent(DEPTH, False, HEURISTIC)
    agents = [None, None]
    agents[minimax_seat] = minimax
    agents[1 - minimax_seat] = alpha

    turns = 0
    while state.get_winner() == -1 and turns < MAX_TURNS:
        state.make(agents[state.turn].choose_move(state))
        turns += 1
    return state.get_winner(), taken, turns, minimax.nodes, alpha.nodes


def run_set(title, minimax_seat, seeds):
    print(title)
    seat_names = ("Minimax", "Alpha-Beta") if minimax_seat == 0 else ("Alpha-Beta", "Minimax")
    wins = {"Minimax": 0, "Alpha-Beta": 0, "draw": 0}
    nodes = {"Minimax": 0, "Alpha-Beta": 0}
    results = []

    for game, seed in enumerate(seeds, start=1):
        winner, taken, turns, minimax_nodes, alpha_nodes = play_game(seed, minimax_seat)
        nodes["Minimax"] += minimax_nodes
        nodes["Alpha-Beta"] += alpha_nodes

        if winner == -1:
            result = "draw"
            wins["draw"] += 1
        elif winner == minimax_seat:
            result = "Minimax"
            wins["Minimax"] += 1
        else:
            result = "Alpha-Beta"
            wins["Alpha-Beta"] += 1
        results.append(result)

        print(f"  game {game:2} | seed {seed:2} | {result:10} wins | "
              f"P0={seat_names[0]:10} P1={seat_names[1]:10} | "
              f"turns {turns:3} | placement {taken}")

    total = len(seeds)
    print(f"  -> Minimax:    {wins['Minimax']:2} W / {wins['Alpha-Beta']:2} L / "
          f"{wins['draw']:2} D  ({wins['Minimax'] / total:.0%} win)")
    print(f"  -> Alpha-Beta: {wins['Alpha-Beta']:2} W / {wins['Minimax']:2} L / "
          f"{wins['draw']:2} D  ({wins['Alpha-Beta'] / total:.0%} win)")
    print(f"  -> nodes: Minimax {nodes['Minimax']}, Alpha-Beta {nodes['Alpha-Beta']} "
          f"({nodes['Alpha-Beta'] / nodes['Minimax']:.0%} of Minimax's nodes)")
    print()
    return wins, results


def run():
    print(f"Minimax vs Alpha-Beta | both depth {DEPTH} | heuristic {HEURISTIC} | move ordering off")
    print(f"{GAMES} games per seat order, using the same {GAMES} openings in both sets")
    print(f"seeds: {SEEDS[0]}..{SEEDS[-1]}, replayed with the seats swapped\n")

    first_wins, first_results = run_set(
        "Set 1: Minimax = Player 0, Alpha-Beta = Player 1",
        minimax_seat=0,
        seeds=SEEDS,
    )
    second_wins, second_results = run_set(
        "Set 2: Alpha-Beta = Player 0, Minimax = Player 1",
        minimax_seat=1,
        seeds=SEEDS,
    )

    games = 2 * GAMES
    minimax_wins = first_wins["Minimax"] + second_wins["Minimax"]
    alpha_wins = first_wins["Alpha-Beta"] + second_wins["Alpha-Beta"]
    draws = first_wins["draw"] + second_wins["draw"]

    print("Overall (both seat orders)")
    print(f"  Minimax:    {minimax_wins:2} W / {alpha_wins:2} L / {draws:2} D  "
          f"({minimax_wins / games:.0%} win)")
    print(f"  Alpha-Beta: {alpha_wins:2} W / {minimax_wins:2} L / {draws:2} D  "
          f"({alpha_wins / games:.0%} win)")

    print("\nPaired openings: who wins when the only change is the seat?")
    seat0_pairs = seat1_pairs = same_agent_pairs = draw_pairs = 0
    for seed, first, second in zip(SEEDS, first_results, second_results):
        if first == "draw" or second == "draw":
            label = "draw"
            draw_pairs += 1
        elif first == second:
            label = f"{first} wins both (agent effect)"
            same_agent_pairs += 1
        elif first == "Minimax":  # Minimax is seat 0 in set 1
            label = "seat 0 wins both"
            seat0_pairs += 1
        else:
            label = "seat 1 wins both"
            seat1_pairs += 1
        print(f"  seed {seed:2}: set1={first:10} set2={second:10} -> {label}")

    print(f"\n  seat 0 won both games: {seat0_pairs}/{GAMES}")
    print(f"  seat 1 won both games: {seat1_pairs}/{GAMES}")
    print(f"  same agent won both:   {same_agent_pairs}/{GAMES}")
    print(f"  pairs with a draw:     {draw_pairs}/{GAMES}")


if __name__ == "__main__":
    run()
