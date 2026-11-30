from typing import NamedTuple

class Move(NamedTuple):
    worker: int
    destination: int
    build: int

BOARD_SIZE = 5
CELL_COUNT = BOARD_SIZE * BOARD_SIZE
EMPTY = -1
DOME = 4
