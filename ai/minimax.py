from ai.evaluation import evaluate, WIN_SCORE

# ai turn → calls minimax → gets legal moves → make one →
# goes deeper (make again) until depth limit or a win → evaluate at that leaf →
# → undo → try the next sibling → each level passes up its best/worst score →
# → the top level picks the move with the best score → only then is that move played for real.


def minimax(state, depth, ai_player):
    #base case
    if state.winner != -1 or depth == 0: #stop el search lw there's a winner or depth hits limit
        return evaluate(state, ai_player)
                                       #el depth hwa 3dd el moves elli a2dr a3mlha wra b3d. ex: cell(1)->cell(2) or cell(1)->cell(3). da kda depth = 2
    #check if there's no legal moves
    moves = state.moves()
    if not moves:
        return -WIN_SCORE if state.turn == ai_player else WIN_SCORE

    #maximizing branch, shoof which branch 3ando the highest score
    if state.turn == ai_player:
        best_score = float("-inf") # -ve infinity 3shan alpha
        for move in moves:
            info = state.make(move) # get move info, check game.py for more context
            score = minimax(state, depth - 1, ai_player) #recurse, and decrement depth
            state.undo(move, info)
            if score > best_score:
                best_score = score
        return best_score

    #minimizing branch, "beta"
    best_score = float("inf")
    for move in moves:
        info = state.make(move)
        score = minimax(state, depth - 1, ai_player)
        state.undo(move, info)
        if score < best_score:
            best_score = score
    return best_score

# find best move fe function lw7dha 3shan ne5ly minimax() teb2a score function only
def find_best_move(state, depth):
    ai_player = state.turn
    best_move = None
    best_score = float("-inf")
    for move in state.moves():
        info = state.make(move)
        score = minimax(state, depth-1, ai_player)
        state.undo(move,info)
        if score > best_score:
            best_score = score
            best_move = move
    return best_move