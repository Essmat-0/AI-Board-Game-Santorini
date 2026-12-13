import random
from core.game import PLACEMENT_ORDER, create_state, legal_placements
from ai.worker import AiWorker

class GameLoop:
    def __init__(self, seats, random_placement=False):
        self.seats = seats # seats 3obara 3n list meen vs meen -> ex: [None, AlphaBetaAgent] y3ny player0:human vs player1:Ai
        self.random_placement = random_placement # lw True (AI vs AI bas), el 4 placements btb2a random
        self.worker = AiWorker() # da msh el worker bta3 santorini, da el thread worker "ai/worker.py"
        self.new_game()

    def new_game(self):
        self.worker.cancel() #check worker.py
        self.phase = "placement" #starting phase btb2a el placement
        self.taken = [] #list 3n el taken cells
        self.state = None #mafish state dlw, 3shan create_state m7taga 4 chosen cells (placement), it will be built when placement phase ends
        self.stats = [] #will store game stats

    def tick(self): #gui will call this method every 50ms
        if self.phase == "placement":
            self.tick_placement()
        elif self.phase == "play":
            self.tick_play()

    def tick_placement(self): #3shan nshof el dor 3la meen y3ml placement.
        #taken is a list of taken cells, ex: [12,6]
        #lma bashoof el length bta3 taken, hytl3 rakm mn 0-3
        #hast5dm el rakm dah as an index for placement_order[0-3]
        #since PLACEMENT_ORDER = [0,1,0,1], y3ny dayman el output bta3 PLACEMENT_ORDER hydeeny 0 or 1
        #seats[] => passed list, bt2ol meen el players elli beyl3bo: ex: seats[None,AI] y3ny human vs ai
        #3shan kda self.seats[0] htb2a = None OR Ai w el 3ks for seats[1]
        seat = self.seats[PLACEMENT_ORDER[len(self.taken)]]
        #law seat = None y3ny human
        if seat is None:
            return
        if self.random_placement:
            cell = random.choice(legal_placements(self.taken)) #random start placement lel AI vs AI
        else:
            cell = seat.choose_placement(self.taken)
        self.add_placement(cell)

    def add_placement(self, cell): 
        self.taken.append(cell)
        if len(self.taken) == len(PLACEMENT_ORDER): #lama taken cells = 4, y3ny placement phase is over
            self.state = create_state(self.taken)
            self.phase = "play"

    def human_place(self, cell):
        if self.phase != "placement":
            return False
        if self.seats[PLACEMENT_ORDER[len(self.taken)]] is not None:
            return False
        if cell not in legal_placements(self.taken):
            return False
        self.add_placement(cell)
        return True

    def tick_play(self):
        if self.state.get_winner() != -1 :
            self.phase = "over"
            return

        seat = self.seats[self.state.turn]
        if seat is None:
            return
        if not self.worker.thinking: #law el worker not busy then sha8alo
            self.worker.start(seat, self.state)
            return
        #law el worker busy, bnshoof el moves elli tal3ha with poll()
        move = self.worker.poll()
        if move is not None:
            self.record_stats(seat, move) #record el stats 2bl ma el move tt3ml 3shan lw el move et3ml el state.turn btt8yr
            self.state.make(move)

    def human_move(self,move):
        if self.phase != "play":
            return False
        if self.state.get_winner() != -1:
            return False
        if self.seats[self.state.turn] is not None:
            return False
        if move not in self.state.moves():
            return False
        self.record_stats(None, move) #record el human move 2bl ma el turn yt8yar
        self.state.make(move)
        return True

    def record_stats(self, agent, move): #return el row + columns
        if agent is None: #human seat
            name, depth, ordering, nodes, seconds, heuristic = "Human", "-", "-", 0, 0.0, "-"
        else:
            name = agent.name
            depth = getattr(agent, "depth", "-")
            ordering = getattr(agent, "move_ordering", "-")
            nodes = agent.last_nodes
            seconds = agent.last_time
            heuristic = getattr(agent, "heuristic", "-")
        self.stats.append((len(self.stats) + 1, #row number 
                           self.state.turn,     #player turn
                           name,                #player name
                           depth,               #agent depth, law mafeesh depth return "-"
                           ordering,            #nafs el kalam
                           nodes,               #return last nodes
                           seconds,             #return last time
                           move,                #return el move
                           heuristic            #H1 / H2 for AI seats, "-" for human
                           )) 