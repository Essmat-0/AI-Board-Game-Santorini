from core.game import State
from gui.move_selector import MoveSelector

state = State()
selector = MoveSelector()
first = [move for move in state.moves() if move.worker == 0][0]

print(selector.click(state, 24), selector.worker)
print(selector.click(state, 6))
print(selector.worker, selector.destination)
print(selector.click(state, first.destination))
print(selector.destination == first.destination)
print(selector.click(state, first.build) == first)
print(selector.worker, selector.destination)


state = State()
state.heights[6] = 2
state.heights[7] = 3
selector = MoveSelector()
print(selector.click(state, 6))
print(selector.click(state, 7))