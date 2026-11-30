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


class State:
    def __init__(self, player0_workers=(6,18), player1_workers=(8,16)):
        self.heights = [0] * CELL_COUNT
        self.occupancy = [EMPTY] * CELL_COUNT # makes a 25 copies of "-1"
        self.worker_positions = [list(player0_workers), list(player1_workers)]
        self.turn = 0
        self.winner = -1
        self.zobrist_hash = 0 # fixed for now

        for player in (0,1):
            for cell in self.worker_positions[player]:
                self.occupancy[cell] = player # beyshof kol player wa2ef 3la anhy cell, w beyktb rakm el player 3la el cell elli wa2ef 3leeha.

    def __str__(self):
        lines =["    "+ "    ".join("ABCDE")]
        for row in range (BOARD_SIZE):
            cells=[]
            for column in range(BOARD_SIZE):
                cell = row * BOARD_SIZE + column
                level = "D" if self.heights[cell] == DOME else str(self.heights[cell])
                owner = self.occupancy[cell]
                cells.append(level + (" " if owner == EMPTY else "XO"[owner]))
            lines.append(f" {row+1}  " + "   ".join(cells))
        return "\n".join(lines)


    def moves (self):
        heights = self.heights
        occupancy = self.occupancy
        player = self.turn
        normal_moves = []
        winning_moves = []

        for worker in (0,1):
            source = self.worker_positions[player][worker] # el cell elli el worker wa2ef 3liha
            # game rules // legal moves
            for destination in NEIGHBORS[source]:
                if occupancy[destination] != EMPTY:
                    continue
                if heights[destination] >= DOME:
                    continue
                if heights[destination] > heights[source] + 1:
                    continue
                if heights[destination] == 3:
                    winning_moves.append(Move(worker, destination, -1))
                    continue
                for build in NEIGHBORS[destination]:
                    if heights[build] >= DOME:
                        continue
                    if occupancy[build] != EMPTY and build != source:
                        continue
                    normal_moves.append(Move(worker, destination, build))

        return winning_moves if winning_moves else normal_moves


    def make(self, move):
        player = self.turn
        source = self.worker_positions[player][move.worker] #get the current player pos

        self.occupancy[source] = EMPTY #the cell htb2a empty
        self.occupancy[move.destination] = player #el cell el gedida will have the player number/name
        self.worker_positions[player][move.worker] = move.destination # worker pos gets the new cell

        previous_winner = self.winner # ex: previous_winner = -1 y3ny mafish winner
        if move.build == -1: # law el height = 3 , then el build htb2a false, y3ny winning
            self.winner = player # save winner
        else : 
            self.heights[move.build] += 1 # build is true

        self.turn = 1 - player
        return ( source, previous_winner)

    def undo(self, move, info):
        source, previous_winner = info
        player = 1 - self.turn

        self.turn = player
        self.winner = previous_winner
        if move.build != -1:
            self.heights[move.build] -= 1 #law el make built something -> rg3ha tany (height - 1)
        # 3ks make - bnrg3 el worker lmkano 
        self.occupancy[move.destination] = EMPTY
        self.occupancy[source] = player
        self.worker_positions[player][move.worker] = source

    def get_winner(self) -> int:
        if self.winner != -1:
            return self.winner
        if not self.moves():
            return 1 - self.turn
        return -1

    def copy(self) -> "State":
        #return copy of the state
        new_state = State()
        new_state.heights = self.heights[:]
        new_state.occupancy = self.occupancy[:]
        new_state.worker_positions = [positions[:] for positions in self.worker_positions]
        new_state.turn = self.turn
        new_state.winner = self.winner
        new_state.zobrist_hash = self.zobrist_hash
        return new_state


PLACEMENT_ORDER = (0, 1, 0, 1)

def legal_placements(taken_cells):
    return [cell for cell in range(CELL_COUNT) if cell not in taken_cells]

def create_state(chosen_cells):
    player0_workers = chosen_cells[0::2]
    player1_workers = chosen_cells[1::2]
    return State(player0_workers, player1_workers)

