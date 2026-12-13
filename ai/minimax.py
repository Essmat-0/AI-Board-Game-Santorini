from ai.evaluation import evaluate, WIN_SCORE, CENTER_VALUES

# ai turn → calls minimax → gets legal moves → make one →
# goes deeper (make again) until depth limit or a win → evaluate at that leaf →
# → undo → try the next sibling → each level passes up its best/worst score →
# → the top level picks the move with the best score → only then is that move played for real.

#sort moves before search explore them, because: the sooner a strong move is found, the more branches alpha-beta can prune/skip
#e2ra el function di b3d ma tfhm ba2y el file el awl w a3ml nafsk msh shayef el "ordering" 3shan tefham a7sn.
def order_moves(state, moves):
    heights = state.heights
    return sorted(
        moves,
        key=lambda move: heights[move.destination] * 10 + CENTER_VALUES[move.destination],
        reverse=True,
    )

def minimax(state, depth, player, alpha, beta, counter, ordering=False, heuristic="H1"):
    counter[0] += 1 #for counting nodes, htnf3 as a comparison for the project's report
    #base case
    if state.winner != -1 or depth == 0: #stop el search lw there's a winner or depth hits limit
        return evaluate(state, player, heuristic)
                                       #el depth hwa 3dd el moves elli a2dr a3mlha wra b3d. ex: cell(1)->cell(2) or cell(1)->cell(3). da kda depth = 2
    #check if there's no legal moves
    moves = state.moves()
    if not moves:
        return -WIN_SCORE if state.turn == player else WIN_SCORE

    if ordering:
        moves = order_moves(state,moves)

    #maximizing branch, shoof which branch 3ando the highest score
    if state.turn == player: #player is fixed for the whole search, y3ny its either ai aw el opponent, mafish "1 - player" zy el files el tanya
        best_score = float("-inf") # -ve infinity 3shan alpha
        for index, move in enumerate(moves): #enumerate 3shan e7na 3ayzen el position of the current move
            info = state.make(move) # get move info, check game.py for more context
            score = minimax(state, depth - 1, player, alpha, beta, counter, ordering, heuristic) #recurse, and decrement depth
            state.undo(move, info)
            if score > best_score:
                best_score = score
            if best_score > alpha:
                alpha = best_score
            if alpha >= beta: #alpha beta pruning 
                counter[1] += len(moves) - index - 1 #3dd el nodes elli et3mlha skip
                break
        return best_score

    #minimizing branch, "beta" -> runs if its the opponents turn (turn != player)
    best_score = float("inf")
    for index, move in enumerate(moves):
        info = state.make(move)
        score = minimax(state, depth - 1, player, alpha, beta, counter, ordering, heuristic)
        state.undo(move, info)
        if score < best_score:
            best_score = score
        if best_score < beta:
            beta = best_score
        if alpha >= beta:
            counter[1] += len(moves) - index - 1
            break
    return best_score

# find best move fe function lw7dha 3shan ne5ly minimax() teb2a score function only
def find_best_move(state, depth, ordering=False, heuristic="H1"):
    player = state.turn #fixed turn, no switching
    counter = [0,0] #[nodes, pruned nodes]
    best_move = None
    alpha = float("-inf")
    moves = state.moves()

    if ordering:
        moves = order_moves(state, moves)
        
    for move in moves:
        info = state.make(move)
        score = minimax(state, depth-1, player, alpha, float("inf"), counter, ordering, heuristic)
        state.undo(move,info)
        if score > alpha:
            alpha = score
            best_move = move
    return best_move, counter[0]

## nafs elli fo2 but without the "Alpha Beta Pruning", plain minimax algorithm
#y3ny mafish alpha or beta, w mafish break
def minimax_plain(state, depth, player, counter, heuristic="H1"):
    counter[0] += 1
    if state.winner != -1 or depth == 0:
        return evaluate(state, player,heuristic)

    moves = state.moves()
    if not moves:
        return -WIN_SCORE if state.turn == player else WIN_SCORE

    if state.turn == player:
        best_score = float("-inf")
        for move in moves:
            info = state.make(move)
            score = minimax_plain(state, depth - 1, player, counter, heuristic)
            state.undo(move, info)
            if score > best_score:
                best_score = score
        return best_score

    best_score = float("inf")
    for move in moves:
        info = state.make(move)
        score = minimax_plain(state, depth - 1, player, counter, heuristic)
        state.undo(move, info)
        if score < best_score:
            best_score = score
    return best_score


def find_best_move_plain(state, depth, heuristic="H1"):
    player = state.turn
    counter = [0]
    best_move = None
    best_score = float("-inf")
    for move in state.moves():
        info = state.make(move)
        score = minimax_plain(state, depth - 1, player, counter, heuristic)
        state.undo(move, info)
        if score > best_score:
            best_score = score
            best_move = move
    return best_move, counter[0]