import threading
import queue

# long story short, hwa background thread to search/explore moves while gui/main board are running almost smoothly. leh almost ? because of "GIL"
class AiWorker:
    def __init__(self):
        self.results = queue.Queue() #FIFO #da el middleman ma been el main game and worker thread
        self.job_id = 0 #rakm el job, zay ay id 3ady
        self.thinking = False #True m3naha en el thread busy, false y3ny free


    def start(self, agent, state): #start the thread
        self.job_id += 1 #increment id
        self.thinking = True #make the thread status = busy
        snapshot = state.copy() #5od copy, mogarrad e7tyat, 3shan lw el main thread(board) changed, el worker thread my4t8lsh 3la state mo5talefa. (ana msh fahem bardo)
        thread = threading.Thread(
            target=self.run, # b2ol lel thread enha ht3ml run lel method elli esmha "run()"
            args=(agent, snapshot, self.job_id), # pass the args to method run(), hpassy el agent(minimax mslan), el copy, w el job id 
            daemon=True, # gui related, 3shan lw el player 2fl el gui mid game, python terminates. 
        )
        thread.start()

    def run(self, agent, snapshot, job_id): # da elli el worker thread hy3mlo
        move = agent.choose_move(snapshot)  # choose move 3ady-> check agents.py
        self.results.put((job_id, move))    # store b2a el (id+move) fi "self.results" -> 3shan el main thread y3mlha retrieve b3d kda

    def poll(self):
        while not self.results.empty():
            job_id, move = self.results.get() # retrieve el job + move
            if job_id == self.job_id: # law el job elli retrieved = el job elli ana sh8al 3leeh
                self.thinking = False # yb2a ana 5lst sho8l -> make thread free again
                return move           # rg3ly b2a el move elli e5tarha  
        return None                   # otherwise return none

    def cancel(self):   #3shan law el player das restart mid game 5sosan lw it was AI's turn.
                        #mn8er cancel -> poll() htfdl shayfa el job_id el adima, w htsht8l 3la el old game's move instead of new game
        self.job_id += 1 # 3shan kda badeelo id gdeed(incrementing)
        self.thinking = False # w since i cancelled the game, yb2a el current thinking state = false, 3shan el new game y2dr ystart a new search 3la tool. 
                                        