import time
from controller.game_loop import GameLoop
from ai.agents import AlphaBetaAgent

loop = GameLoop([AlphaBetaAgent(2), AlphaBetaAgent(3, True)])
ticks = 0
while loop.phase != "over" and ticks < 5000:
    loop.tick()
    ticks += 1
    time.sleep(0.01)

print("rows:", len(loop.stats), "| winner:", loop.state.get_winner())
for row in loop.stats[:4]:
    print(row)
for player in (0, 1):
    total = sum(row[5] for row in loop.stats if row[1] == player)
    print("player", player, "total nodes", total)

loop.new_game()
print("after restart:", loop.stats)