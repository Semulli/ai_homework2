import pytest
from game import (
    initial_state, actions, result, winner,
    terminal, utility, X, O, EMPTY
)

def test_initial_state():
    board = initial_state(3)
    assert len(board) == 3
    assert all(len(row) == 3 for row in board)
    assert all(cell == EMPTY for row in board for cell in row)

def test_actions_empty_board():
    board = initial_state(3)
    moves = actions(board)
    assert len(moves) == 9
    assert (0,0) in moves
    assert (2,2) in moves

def test_result_does_not_mutate():
    board = initial_state(3)
    new_board = result(board, (1,1))
    assert board[1][1] == EMPTY      # original unchanged
    assert new_board[1][1] == X      # X always starts

def test_winner_row():
    board = [
        [X, X, X],
        [EMPTY, O, EMPTY],
        [O, EMPTY, EMPTY]
    ]
    assert winner(board, 3) == X

def test_winner_column():
    board = [
        [O, X, EMPTY],
        [O, X, EMPTY],
        [O, EMPTY, X]
    ]
    assert winner(board, 3) == O

def test_winner_diagonal():
    board = [
        [X, O, EMPTY],
        [O, X, EMPTY],
        [EMPTY, EMPTY, X]
    ]
    assert winner(board, 3) == X

def test_terminal_draw():
    board = [
        [X, O, X],
        [X, O, O],
        [O, X, O]
    ]
    assert terminal(board, 3) is True
    assert utility(board, 3) == 0

def test_terminal_win():
    board = [
        [X, X, X],
        [O, O, EMPTY],
        [EMPTY, EMPTY, EMPTY]
    ]
    assert terminal(board, 3) is True
    assert utility(board, 3) == 1
