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

#b3ml highlight lel cells elli feha optional moves, zy el chess and other board games
    def highlights(self,state):
        positions = state.worker_positions[state.turn]
        moves = self.candidates(state)
        options = set() #collection of unique values
        chosen = set() # el5 el5

        if self.worker is None: #lw no worker chosen
            for move in moves: #legal moves
                options.add(positions[move.worker]) #7ott el moves fe el collection 
        elif self.destination is None: #worker chosen bas mafeesh destination chosen lessa
            chosen.add(positions[self.worker]) #7ott el worker's pos gwa chosen collection
            for move in moves: #legal moves
                options.add(move.destination) # 7ott el legal moves bta3t el worker
        else: #el worker w el destination is chosen, y3ny el click elli gaya is a build click
            chosen.add(positions[self.worker]) #7ott el worker
            chosen.add(self.destination) #7ott el destination
            for move in moves: #legal moves
                if move.build != -1: #lw msh winning move - y3ny build != false
                    options.add(move.build) #7ott el build move fe el option collection
        return options, chosen   # rg3ly el 2 collections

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


