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
    # board
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    no_of_X = 0
    no_of_O = 0
    for row in board:
        no_of_X += row.count(X)
        no_of_O += row.count(O)
    if no_of_X == no_of_O:
        return X
    else:
        return O 



def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    moves = set()
    for i, row in enumerate(board):
        for j, val in enumerate(row):
            if val == None:
                moves.add((i, j))
    return moves


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    new_board = copy.deepcopy(board)
    i, j = action
    if new_board[i][j] != None:
        raise RuntimeError
    elif i > 2 or j > 2 or i < 0 or j < 0:
        raise RuntimeError
    else:
        new_board[i][j] = player(board)
    return new_board

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    r1 = board[0]; r2 = board[1]; r3 = board[2]
    c1 = [board[0][0],board[1][0],board[2][0]]
    c2 = [board[0][1],board[1][1],board[2][1]]
    c3 = [board[0][2],board[1][2],board[2][2]]
    d1 = [board[0][0],board[1][1],board[2][2]]
    d2 = [board[0][2],board[1][1],board[2][0]]
    lines = [r1, r2, r3, c1, c2, c3, d1, d2]

    for line in lines:
        if line.count(X) == 3 and line.count(O) != 3:
            return X
        elif line.count(O) == 3 and line.count(X) != 3:
            return O 
    return None
    


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None or (board[0].count(None) + board[1].count(None) + board[2].count(None) == 0):
        return True
    else:
        return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    state = winner(board)
    if state == X:
        return 1
    elif state == O:
        return -1
    else:
        return 0



def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None
    else:
        possible_actions = actions(board)
        best_board = find_best_move(board)[0]
        for action in possible_actions:
            if result(board, action) == best_board:
                return action


def find_best_move(board):
    if terminal(board): return (board, utility(board))

    board_player = player(board)
    possible_actions = actions(board)
    new_boards = []
    for action in possible_actions:
        new_boards.append(result(board, action))
    if board_player == X:
        max_board = max(new_boards,key = lambda b : find_best_move(b)[1])
        max_val = find_best_move(max_board)[1]
        return (max_board, max_val)
    else:
        min_board =  min(new_boards,key = lambda b : find_best_move(b)[1])
        min_val = find_best_move(min_board)[1]
        return (min_board, min_val)
    
