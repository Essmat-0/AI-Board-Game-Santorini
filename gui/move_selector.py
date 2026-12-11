class MoveSelector:
    def __init__(self):
        self.reset()

    def reset(self):
        self.worker = None #Not chosen yet
        self.destination = None #not chosen yet

    def candidates(self, state):
        return [
            move for move in state.moves() #return legal moves
            if(self.worker is None or move.worker == self.worker) #all legal moves law mafish worker chosen aw worker specific moves law fe worker choosen
            and(self.destination is None or move.destination == self.destination) #all legal moves lw mafish destination choosen aw el5 el5 zy ell fo2
        ]

    def click(self, state, cell):
        
        positions = state.worker_positions[state.turn] #get position
        
        if self.destination is None and cell in positions: #shoof law ana msh already m5tar destination + et2kd en el cell elli dost 3leeha de bta3t el worker bta3y (cell in positions)
            self.worker = positions.index(cell) # store el worker's number -> law el postions = [6,12] w ana dost 3la 12 yb2a self.worker = 1, el worker's number
            return None #return none, ana kda e5tart el worker bas
        
        if self.worker is None: #law ma5tartsh worker bardo b3d el block elli fo2, return none
            return None
        
        options = self.candidates(state) #retrieve el candidate cells/moves 
        
        if self.destination is None: #law ma5trtsh destination cell, y3ny lessa hat7rk
            matching = [] #collect kol el moves elli dost 3la el cell bta3tha
            for move in options:
                if move.destination == cell:
                    matching.append(move) #collect
            if not matching: #lw mafeesh move 
                return None
            if matching[0].build == -1: #lw mafeesh build -> y3ny winning move, yb2a return only the first click, 3shan if winning move yb2a mafesh build click
                self.reset() #e3ml reset
                return matching[0] # return first cell clicked, first move
            self.destination = cell #store el destination = el cell bta3ty
            return None #otherwise return none
           
        for move in options: #since el worker + destination are chosen, loop el moves
            if move.build == cell: # law el move = cell, w destination is chosen, da m3nah enha build cell
                self.reset() # call reset 3shan trg3 el worker w destination to none
                return move # return this move worker(destination + build)
        return None #if failed, return none, y3ny no move matched,


