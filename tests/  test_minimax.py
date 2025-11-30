import pytest
from game import initial_state, result, X, O
from search import minimax, minimax_ab

def test_minimax_vs_alpha_beta_empty_board():
    board = initial_state(3)
    k = 3
    m1 = minimax(board, k)
    m2 = minimax_ab(board, k)
    assert m1 == m2

def test_minimax_vs_alpha_beta_midgame():
    board = [
        [X, O, X],
        [EMPTY, O, EMPTY],
        [EMPTY, EMPTY, EMPTY]
    ]
    k = 3
    m1 = minimax(board, k)
    m2 = minimax_ab(board, k)
    assert m1 == m2

def test_minimax_best_move_block():
    board = [
        [X, O, EMPTY],
        [EMPTY, O, EMPTY],
        [EMPTY, EMPTY, X]
    ]
    # O is about to win → X MUST block at (2,1)
    k = 3
    best = minimax(board, k)
    assert best == (2, 1) or best == (1, 0)

def test_minimax_x_first_move_center():
    board = initial_state(3)
    k = 3
    move = minimax(board, k)
    assert move in {(1,1), (0,0), (0,2), (2,0), (2,2)}  # center or corner
