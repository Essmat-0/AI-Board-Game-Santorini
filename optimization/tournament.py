import random
from tests.benchmark import make_position
from ai import evaluation
from ai.agents import AlphaBetaAgent

BASELINE = dict(evaluation.WEIGHTS) #copy el evalution weights # de el weights bta3tna (before tuning)
OPENING_MOVES = 4
MAX_TURNS = 200
CANDIDATES = 40
DEPTH = 3
OPENINGS = 10


#btktb it's own weights into the global Weights elli fe evalution.py -> 3shan myb2ash fe fixed weights values
class WeightedAgent:
    def __init__(self, weights, depth):
        self.weights = weights
        self.agent = AlphaBetaAgent(depth, True)

    def choose_move(self, state):
        evaluation.WEIGHTS.update(self.weights)
        return self.agent.choose_move(state)


def play_game(agents, seed):
    state = make_position(OPENING_MOVES, seed) #seed 3shan n2dr nt7km fe el opening, 3shan myb2ash kol el games shabh b3d
    turns = 0
    while state.get_winner() == -1 and turns < MAX_TURNS:
        state.make(agents[state.turn].choose_move(state))
        turns += 1
    return state.get_winner()


def play_match(candidate, depth, openings):
    wins = losses = draws = 0
    for seed in range(openings):
        for candidate_seat in (0, 1): #el3b marra w el candidate = player0 w mare =player1
            players = [WeightedAgent(BASELINE, depth), WeightedAgent(BASELINE, depth)]
            players[candidate_seat] = WeightedAgent(candidate, depth)
            winner = play_game(players, seed)
            if winner == -1:
                draws += 1
            elif winner == candidate_seat:
                wins += 1
            else:
                losses += 1
    return wins, losses, draws


def random_candidate(rng):
    return {
        "height": BASELINE["height"], #el height thabta 3shan heya el natural reference w el main term fe el evaluation, even if it wasn't, kan lazem n3ml fixed l7aga 3shan
                                      #3shan ntgnb moshkla enhom yb2o nafs el player bas different sizes (ex: (10,20,30) = (20,40,60) != (10,40,60) )
        "center": rng.randint(0,10),
        "mobility": rng.randint(0,5),
        "threat": rng.randint(0,100),
    }

def fitness_score(wins, loses, draws):
    return (wins + 0.5 * draws) / (wins + loses + draws) #جايب المعادله من جوجل, انا مش مذاكر ماث

def run():
    rng = random.Random(25)# 25 = random seed 
    results = []
    for number in range(1, CANDIDATES + 1):
        candidate = random_candidate(rng)
        wins, loses, draws = play_match(candidate, DEPTH, OPENINGS)
        score = fitness_score(wins, loses, draws)
        results.append((score, candidate, wins, loses, draws))
        print(f"{number:>3}  {score:.3f}  W{wins}  L{loses}  D{draws} | {candidate}")

    results.sort(key=lambda row: row[0], reverse=True)
    print("ranking: ")
    for score, candidate, wins, loses, draws, in results:
        print(f"{score} W{wins}  L{loses}  D{draws} | {candidate}")

#based on previous run those the top scores:
FINALISTS = [
    {"height": 10, "center": 6, "mobility": 0, "threat": 27},
    {"height": 10, "center": 8, "mobility": 0, "threat": 81},
    {"height": 10, "center": 9, "mobility": 0, "threat": 65},
    {"height": 10, "center": 7, "mobility": 0, "threat": 63},
    {"height": 10, "center": 7, "mobility": 0, "threat": 61},
]

#final match hn3ml loop bdl mn openings seed (0,old_openings) han5aleha mn (old_openings, old_openings+new_openings) ex: (0,10) -> (10,50)
#3shan ngarb 3la seeds mo5talefa
def play_match_final(candidate, depth, openings, first_seed=0):
    wins = losses = draws = 0
    for seed in range(first_seed, first_seed + openings):
        for candidate_seat in (0, 1): #el3b marra w el candidate = player0 w mare =player1
            players = [WeightedAgent(BASELINE, depth), WeightedAgent(BASELINE, depth)]
            players[candidate_seat] = WeightedAgent(candidate, depth)
            winner = play_game(players, seed)
            if winner == -1:
                draws += 1
            elif winner == candidate_seat:
                wins += 1
            else:
                losses += 1
    return wins, losses, draws

def retest():
    for candidate in FINALISTS:
        wins, loses, draws = play_match_final(candidate, 3, 40, first_seed=10)
        print(f"{fitness_score(wins, loses, draws):.3f}  W{wins} L{loses} D{draws}  {candidate}", flush=True)

if __name__ == "__main__":
    retest()
