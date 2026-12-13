from core.game import NEIGHBORS, DOME, EMPTY, BOARD_SIZE, CELL_COUNT
WIN_SCORE = 10000 ## akbr rakm
WEIGHTS = {  #four H1 components
    "height": 10,
    "center": 3,
    "mobility": 2,
    "threat": 50, 
}
# state = el board kolha, el game nafso, player = player 3ady msh m7taga 7aga
def height_score(state, player): # score 3shan ye7sb meen 3ando advantage fe el heights
    opponent = 1 - player
    my_height = sum(state.heights[cell] for cell in state.worker_positions[player]) # iterate through my cells(elli ana wa2ef 3leeha)
    opponent_height = sum(state.heights[cell] for cell in state.worker_positions[opponent]) # vice versa
    return my_height - opponent_height ## positive -> ana a3la men opponent, negative -> hwa a3la menny

def build_center_values(): # same as core/game.py@build_neighbors(), b3ml table bas el marra de badl ma kol el cells teb2a = zero
    table = []                                                      # ana ba7ot values based on the distance from center
    middle = BOARD_SIZE // 2                                        # center = 2, ab3d mn el center by one cell = 1 , ab3d mn el center by 2 = 0
    for cell in range(CELL_COUNT):
        row, column = divmod(cell, BOARD_SIZE)
        distance = max(abs(row - middle), abs(column - middle))
        table.append(middle - distance)
    return table

CENTER_VALUES = build_center_values()

def center_score(state, player): #score, kol ma tkoon a2rb lel center kol ma el control bta3d 3la el board/game yb2a a3la
    opponent = 1 - player
    my_center = sum(CENTER_VALUES[cell] for cell in state.worker_positions[player])
    opponent_center = sum(CENTER_VALUES[cell] for cell in state.worker_positions[opponent])
    return my_center - opponent_center # e7sb meen a2rb mn center, positive->me(ai), negative->opponent

def count_reachable_cells(state, player): ## e7sb 3add el cells elli workers t2dr tro7lha
    total = 0 
    for source in state.worker_positions[player]: # source = el cell elli ana wa2ef 3leeha
        source_height = state.heights[source]
        ## game rules -> same as function move() in game.py
        ## nafs el concept, bashoof el awl el legal moves w b3deen increment total
        for destination in NEIGHBORS[source]:
            if state.occupancy[destination] != EMPTY :
                continue
            if state.heights[destination] >= DOME :
                continue
            if state.heights[destination] > source_height + 1:
                continue
            total += 1 
    return total

def mobility_score(state, player): ## score 3shan yshoof meen 3ndo 7rkat aktr fe el board
    return count_reachable_cells(state, player) - count_reachable_cells(state, 1 - player)# (1-player) = opponent # positive -> ana a2dr at7rk aktr, negative el 3ks


def count_winning_cells(state, player): # e7sb el cells elli lw ro7tlha haksb
    total = 0
    for source in state.worker_positions[player]:
        # lw el height bta3 el cell elli ana wa2ef 3leeha as8r mn 2, then continue, 3shan da msh win condition!
        if state.heights[source] < 2:
            continue
        # else, shoof el cells el neighbors(elli gamby) : lw fadya w el hieght bta3a = 3 then increment total
        for destination in NEIGHBORS[source]:
            if state.occupancy[destination] != EMPTY:
                continue
            if state.heights[destination] == 3:
                total += 1

    return total

def threat_score(state, player): # e7sb meen 3ndo winning cells aktr, esmo threat 3shan critical, lw el opponent 3ndo winning cells aktr, yb2a el ai fe moshkla!
    return count_winning_cells(state, player) - count_winning_cells(state, 1 - player) # +ve -> ana 3ndy winning cells aktr , -ve -> el 3ks

#eh a3la height a2dr arohlha fe next move le kol worker
def reach_height(state, player):
    total = 0
    for source in state.worker_positions[player]:
        source_height = state.heights[source]
        best = source_height
        for destination in NEIGHBORS[source]:
            if state.occupancy[destination] != EMPTY:
                continue
            if state.heights[destination] >= DOME:
                continue
            if state.heights[destination] > source_height + 1:
                continue
            if state.heights[destination] > best:
                best = state.heights[destination]
        total += best
    return total

def count_climbs(state, player): #3dd el moves elli btl3ny l cell a3la mn elli ana wa2ef 3aleha
    total = 0
    for source in state.worker_positions[player]:
        source_height = state.heights[source]
        for destination in NEIGHBORS[source]:
            if state.occupancy[destination] != EMPTY:
                continue
            if state.heights[destination] >= DOME:
                continue
            if state.heights[destination] > source_height + 1:
                continue
            if state.heights[destination] > source_height:
                total += 1
    return total

# e3ml evaluation b2a w shoof el weights, aka : Who has the upper hand?
def h1(state, player):
    return (
        WEIGHTS["height"] * height_score(state,player)
        + WEIGHTS["center"] * center_score(state, player)
        + WEIGHTS["mobility"] * mobility_score(state, player)
        + WEIGHTS["threat"] * threat_score(state, player)
    )

H2_WEIGHTS = {
    "reach": 10,
    "climb": 4,
}

def h2(state, player): #h1 btshoof el current height, h2 btshoof el next move's current height
    opponent = 1 - player
    reach = reach_height(state, player) - reach_height(state, opponent)
    climb =count_climbs(state, player) - count_climbs(state, opponent)
    return H2_WEIGHTS["reach"] * reach + H2_WEIGHTS["climb"] * climb

HEURISTICS = {"H1": h1, "H2": h2}

def evaluate(state, player, heuristic="H1"):
     # et2kd el awl en el game msh 5lsan xD, law winner = 1 then el winner already et7dd.
        if state.winner != -1:
            # retrun win_score lw ana elli ksbt, return -ve win_score lw opponent kesb
            return WIN_SCORE if state.winner == player else -WIN_SCORE
        # law el game msh 5lsan (winner = -1 ) then e7sb el weights! 
        return HEURISTICS[heuristic](state, player)