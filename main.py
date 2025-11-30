import utils.transport
import utils.session
from game import initial_state, result, winner, terminal
from search import minimax_ab

def print_board(board):
    for row in board:
        print(" ".join(row))
    print()

board = initial_state(3)
k = 3

while True:
    print_board(board)

    if terminal(board, k):
        print("Winner:", winner(board, k))
        break

    move = minimax_ab(board, k)
    print("AI move:", move)
    board = result(board, move)
