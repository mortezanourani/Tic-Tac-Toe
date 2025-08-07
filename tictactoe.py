"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    # Returns starting state of the board.

    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    # Returns player who has the next turn on a board.

    if board == initial_state():
        return X

    board_cells = [cell for row in board for cell in row]
    x_count = board_cells.count(X)
    o_count = board_cells.count(O)
    if x_count > o_count:
        return O
    else:
        return X


def actions(board):
    # Returns set of all possible actions (i, j) available on the board.

    possible_actions = set()

    for i, row in enumerate(board):
        for j, cell in enumerate(row):
            if cell is EMPTY:
                possible_actions.add((i, j))

    return possible_actions


def result(board, action):
    # Returns the board that results from making move (i, j) on the board.

    if action not in actions(board):
        raise "Invalid Cell"

    temp_board = copy.deepcopy(board)

    i, j = action
    temp_board[i][j] = player(board)

    return temp_board


def winner(board):
    # Returns the winner of the game, if there is one.

    # Horizontal winner
    if [X, X, X] in board:
        return X

    if [O, O, O] in board:
        return O

    # Vertical winner
    transposed_board = [[board[j][i] for j in range(len(board))] for i in range(len(board[0]))]
    if [X, X, X] in transposed_board:
        return X

    if [O, O, O] in transposed_board:
        return O

    # Diagonal winner
    diagonal_board = [[board[i][i] for i in range(len(board))], [board[i][-i-1] for i in range(len(board))]]
    if [X, X, X] in diagonal_board:
        return X

    if [O, O, O] in diagonal_board:
        return O

    return None


def terminal(board):
    # Returns True if game is over, False otherwise.

    board_cells = [cell for row in board for cell in row]
    return (winner(board) == X or winner(board) == O or EMPTY not in board_cells)


def utility(board):
    # Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    
    if winner(board) == X:
        return 1
    elif winner(board) == O:
        return -1
    else:
        return 0


def min_value(board):

    if terminal(board):
        return utility(board), None

    v = float('inf')
    best_action = None

    for action in actions(board):
        max_result, _ = max_value(result(board, action))
        if max_result < v:
            v = max_result
            best_action = action
    return v, best_action


def max_value(board):

    if terminal(board):
        return utility(board), None

    v = float('-inf')
    best_action = None

    for action in actions(board):
        min_result, _ = min_value(result(board, action))
        if min_result > v:
            v = min_result
            best_action = action

    return v, best_action


def minimax(board):
    # Returns the optimal action for the current player on the board.

    if terminal(board):
        return None

    if player(board) is X:
        _, move = max_value(board)
    else:
        _, move = min_value(board)

    return move

