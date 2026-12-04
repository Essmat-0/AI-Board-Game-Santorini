from core.game import PLACEMENT_ORDER, create_state
from ai.agents import RandomAgent


def play(agents, max_turns=300):
    taken = []
    for player in PLACEMENT_ORDER:
        taken.append(agents[player].choose_placement(taken))

    state = create_state(taken)
    turns = 0
    while state.get_winner() == -1 and turns < max_turns:
        move = agents[state.turn].choose_move(state)
        state.make(move)
        turns += 1
    return state, turns


if __name__ == "__main__":
    for seed in range(5):
        agents = [RandomAgent(seed), RandomAgent(seed + 100)]
        state, turns = play(agents)
        print(f"seed {seed}: winner = {state.get_winner()}, turns = {turns}")
    print(state)