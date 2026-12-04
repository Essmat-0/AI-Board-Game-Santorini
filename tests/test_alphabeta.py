from tests.play_random import play
from ai.agents import RandomAgent, AlphaBetaAgent

GAMES = 10

def run():
    for ai_seat in (0, 1):
        ai_wins = 0
        total_nodes = 0
        for seed in range(GAMES):
            ai = AlphaBetaAgent(3)
            rnd = RandomAgent(seed)
            agents = [ai, rnd] if ai_seat == 0 else [rnd, ai]
            state, turns = play(agents)
            if state.get_winner() == ai_seat:
                ai_wins += 1
            total_nodes += ai.nodes
        print(f"AI as player {ai_seat}: won {ai_wins}/{GAMES}, avg nodes per game {total_nodes // GAMES}")

if __name__ == "__main__":
    run()