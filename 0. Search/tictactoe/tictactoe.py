"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x_sum = sum([1 for row in board for cell in row if cell == X])
    o_sum = sum([1 for row in board for cell in row if cell == O])
    if x_sum > o_sum:
        return O
    return X


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    return {(i, j) for i in range(3) for j in range(3) if board[i][j] == EMPTY}


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if action not in actions(board):
        raise Exception("Invalid action")
    i, j = action
    new_board = copy.deepcopy(board)
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    def check_rows(board, mark):
        for row in board:
            if all(cell == mark for cell in row):
                return True
        return False
    
    def check_columns(board, mark):
        for col in range(3):
            if all(board[row][col] == mark for row in range(3)):
                return True
        return False
    
    def check_diagonals(board, mark):
        return all(board[i][i] == mark for i in range(3)) or all(board[i][2 - i] == mark for i in range(3))

    if check_rows(board, X) or check_columns(board, X) or check_diagonals(board, X):
        return X
    if check_rows(board, O) or check_columns(board, O) or check_diagonals(board, O):
        return O
    return None



def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    winning_player = winner(board)
    if winning_player == X or winning_player == O:
        return True
    return all(cell is not EMPTY for row in board for cell in row)
    


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    winning_player = winner(board)
    if winning_player == X:
        return 1
    elif winning_player == O:
        return -1
    else:
        return 0



def min_value(board, alpha=-math.inf, beta=math.inf):
    """
    Returns the minimum value of the board, playing as O.
    Implements alpha-beta pruning.
    """
    if terminal(board):
        return utility(board)
    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action), alpha, beta))
        if v <= alpha:
            return v
        beta = min(beta, v)
    return v

def max_value(board, alpha=-math.inf, beta=math.inf):
    """
    Returns the maximum value of the board, playing as X.
    Implements alpha-beta pruning.
    """
    if terminal(board):
        return utility(board)
    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action), alpha, beta))
        if v >= beta:
            return v
        alpha = max(alpha, v)
    return v


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None

    current_player = player(board)

    if current_player == X:
        best_value = -math.inf
        best_action = None
        for action in actions(board):
            value = min_value(result(board, action))
            if value > best_value:
                best_value = value
                best_action = action
        return best_action
    else:
        best_value = math.inf
        best_action = None
        for action in actions(board):
            value = max_value(result(board, action))
            if value < best_value:
                best_value = value
                best_action = action
        return best_action