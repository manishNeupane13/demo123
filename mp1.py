import numpy as np
import queue



def print_intro():
    """
    Prints introductory information about the project,
    including course title, project name, semester, and author.
    """
    print('Artificial Intelligence')
    print('MP1: A* for Sliding Puzzle')
    print('SEMESTER: FALL SEM, 2025')
    print('NAME: MANISH NEUPANE')
    print()

class PuzzleState():
    SOLVED_PUZZLE = np.arange(9).reshape((3, 3))

    def __init__(self,conf,g,predState):
        self.puzzle = conf     # Configuration of the state
        self.gcost = g         # Path cost
        self._compute_heuristic_cost()  # Set heuristic cost
        self.fcost = self.gcost + self.hcost
        self.pred = predState  # Predecesor state
        self.zeroloc = np.argwhere(self.puzzle == 0)[0]
        self.action_from_pred = None
    
    def __hash__(self):
        return tuple(self.puzzle.ravel()).__hash__()
    
    def _compute_heuristic_cost(self):
        """
        Computes the Manhattan distance heuristic (h-cost) for A* search.
        """
        self.hcost = 0
        for i in range(3):
            for j in range(3):
                val = self.puzzle[i][j]
                if val != 0:  # skip the blank
                    # where this value should be in solved puzzle
                    goal_row, goal_col = divmod(val, 3)
                    self.hcost += abs(i - goal_row) + abs(j - goal_col)
    
    def is_goal(self):
        return np.array_equal(PuzzleState.SOLVED_PUZZLE,self.puzzle)
    
    def __eq__(self, other):
        return np.array_equal(self.puzzle, other.puzzle)
    
    def __lt__(self, other):
        return self.fcost < other.fcost
    
    def __str__(self):
        return np.str_(self.puzzle)
    
    move = 0
    
    def show_path(self):
        if self.pred is not None:
            self.pred.show_path()
        
        if PuzzleState.move==0:
            print('START')
        else:
            print('Move',PuzzleState.move, 'ACTION:', self.action_from_pred)
        PuzzleState.move = PuzzleState.move + 1
        print(self)
    
    def can_move(self, direction):
        """
        Determines whether the blank tile (0) can move in the specified direction.
        
        Parameters:
        - direction: 'up', 'down', 'left', or 'right'

        Returns:
        - True if move is possible, False otherwise
        """
        row, col = self.zeroloc
        if direction == "up":
            return row > 0
        elif direction == "down":
            return row < 2
        elif direction == "left":
            return col > 0
        elif direction == "right":
            return col < 2
        return False
        
    def gen_next_state(self, direction):
        """
        Generates the next PuzzleState by moving the blank tile in the specified direction.

        Parameters:
        - direction: 'up', 'down', 'left', or 'right'

        Returns:
        - A new PuzzleState object after applying the move
        """
        row, col = self.zeroloc
        new_puzzle = self.puzzle.copy()
        if direction == "up":
            new_row, new_col = row - 1, col
        elif direction == "down":
            new_row, new_col = row + 1, col
        elif direction == "left":
            new_row, new_col = row, col - 1
        elif direction == "right":
            new_row, new_col = row, col + 1
        else:
            raise ValueError("Invalid direction")
        # Swap blank with the target tile
        new_puzzle[row, col], new_puzzle[new_row, new_col] = new_puzzle[new_row, new_col], new_puzzle[row, col]
        next_state = PuzzleState(new_puzzle, self.gcost + 1, self)
        next_state.action_from_pred = direction
        return next_state
            





# Print project information
print_intro()

# load random start state onto frontier priority queue
frontier = queue.PriorityQueue()
a = np.loadtxt('mp1input3.txt', dtype=np.int32)
start_state = PuzzleState(a,0,None)

frontier.put(start_state)

closed_set = set()

num_states = 0
while not frontier.empty():
    #  choose state at front of priority queue
    next_state = frontier.get()
    num_states = num_states + 1

    #  if goal then quit and return path
    if next_state.is_goal():
        next_state.show_path()
        break
    
    # Add state chosen for expansion to closed_set
    closed_set.add(next_state)
    
    # Expand state (up to 4 moves possible)
    possible_moves = ['up','down','left','right']
    for move in possible_moves:
        if next_state.can_move(move):
            neighbor = next_state.gen_next_state(move)
            if neighbor in closed_set:
                continue
            if neighbor not in frontier.queue:                           
                frontier.put(neighbor)
            # If it's already in the frontier, it's gauranteed to have lower cost, so no need to update

print('\nNumber of states visited =',num_states)

    