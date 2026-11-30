from typing import NamedTuple

class Move(NamedTuple):
    worker: int
    destination: int
    build: int

BOARD_SIZE = 5
CELL_COUNT = BOARD_SIZE * BOARD_SIZE
EMPTY = -1
DOME = 4

def build_neighbors(): # mission : hy3ml table / map wazefto eno y3rf koll el cells elli gmb el cell elli hwa wa2ef 3leha
    table = [] 
    for cell in range(CELL_COUNT):
        row, column = divmod(cell, BOARD_SIZE) #divmod beytl3 rakm el row w rakm el column lw edinalo rkm el cell w el boardsize 
        adjacent = []
        for row_step in (-1,0,1): # -1 = etl3 fo2 , 0 5lik fe nfs el row, 1 enzl t7t
            for column_step in (-1,0,1): # -1 left, 0 nafs el column, 1 right
                if row_step == 0 and column_step == 0:
                    continue
                new_row = row + row_step          # row that will be added to el list aw tuple
                new_column = column + column_step # column that will etc etc ...
                if 0<=new_row < BOARD_SIZE and 0 <= new_column < BOARD_SIZE: #Check lw el r,c gwa el table (boundaries)
                    adjacent.append(new_row * BOARD_SIZE + new_column)
        table.append(tuple(adjacent))
    return table

NEIGHBORS = build_neighbors()


