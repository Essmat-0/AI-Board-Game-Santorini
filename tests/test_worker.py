import time
from core.game import State
from ai.agents import AlphaBetaAgent
from ai.worker import AiWorker

worker = AiWorker()
agent = AlphaBetaAgent(4)
state = State()

worker.start(agent, state)
print("thinking right after start:", worker.thinking)

ticks = 0
move = None
while move is None:
    move = worker.poll()
    ticks += 1
    time.sleep(0.05)

print("ticks while waiting:", ticks)
print("move:", move)
print("thinking after result:", worker.thinking)