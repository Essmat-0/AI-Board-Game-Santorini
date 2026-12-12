from core.game import State
from ai.agents import MinimaxAgent, AlphaBetaAgent

state = State()

for agent in (MinimaxAgent(2), AlphaBetaAgent(2), AlphaBetaAgent(2, True)):
    agent.choose_move(state)
    print(agent.name, agent.last_nodes, f"{agent.last_time:.3f}s", agent.nodes)

print("--- two moves in a row ---")
agent = AlphaBetaAgent(3)
agent.choose_move(state)
print(agent.last_nodes, agent.nodes)
agent.choose_move(state)
print(agent.last_nodes, agent.nodes)