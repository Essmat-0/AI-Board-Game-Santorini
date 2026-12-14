import random
import time
from controller.game_loop import GameLoop
from ai.agents import AlphaBetaAgent
from core.game import Move, legal_placements

loop = GameLoop([None, AlphaBetaAgent(3)])
print(loop.phase, loop.taken, loop.state)
print(loop.seats)
print("--- AI vs AI placement ---")
loop = GameLoop([AlphaBetaAgent(3), AlphaBetaAgent(3)])
for _ in range(4):
    loop.tick()
    print(loop.taken)
print(loop.phase)
print(loop.state)

print("--- human waits ---")
loop = GameLoop([None, AlphaBetaAgent(3)])
loop.tick()
loop.tick()
print(loop.taken, loop.phase)
loop.add_placement(12)
loop.tick()
print(loop.taken, loop.phase)

print("--- full AI vs AI game ---")
loop = GameLoop([AlphaBetaAgent(2), AlphaBetaAgent(2)])
ticks = 0
while loop.phase != "over" and ticks < 5000:
    loop.tick()
    ticks += 1
    time.sleep(0.01)
print("phase:", loop.phase, "| winner:", loop.state.get_winner(), "| ticks:", ticks)
print(loop.state)


print("--- human input checks ---")
loop = GameLoop([None, AlphaBetaAgent(2)])
print(loop.human_place(12))
print(loop.human_place(12))
loop.tick()
print(loop.human_place(12))
print(loop.human_place(7))
loop.tick()
print(loop.phase, loop.taken)
print(loop.human_move(Move(0, 0, 0)))
print(loop.human_move(loop.state.moves()[0]))
print(loop.human_move(loop.state.moves()[0]))


def human_vs_ai(seats):
    rng = random.Random(1)
    loop = GameLoop(seats)
    ticks = 0
    while loop.phase != "over" and ticks < 5000:
        if loop.phase == "placement":
            loop.human_place(rng.choice(legal_placements(loop.taken)))
        elif loop.phase == "play":
            moves = loop.state.moves()
            if moves:
                loop.human_move(rng.choice(moves))
        loop.tick()
        ticks += 1
        time.sleep(0.01)
    return loop, ticks

print("--- human vs AI ---")
for name, seats in (("human first", [None, AlphaBetaAgent(2)]),
                    ("AI first", [AlphaBetaAgent(2), None])):
    loop, ticks = human_vs_ai(seats)
    print(name, "| phase:", loop.phase, "| winner:", loop.state.get_winner(), "| ticks:", ticks)

print("--- random AI vs AI placement ---")
loop = GameLoop([AlphaBetaAgent(1), AlphaBetaAgent(1)], random_placement=True)
for _ in range(4):
    loop.tick()
print("taken:", loop.taken, "| phase:", loop.phase)
assert len(set(loop.taken)) == 4, "random placement must use four different cells"
print("stats rows right after placement:", len(loop.stats))