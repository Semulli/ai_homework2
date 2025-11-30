X, O, EMPTY = "X", "O", "."

import copy

def initial_state(m=3):
    return [[EMPTY for _ in range(m)] for _ in range(m)]

def player(board):
    flat = sum(board, [])
    return X if flat.count(X) == flat.count(O) else O

def actions(board):
    return {(r, c)
            for r in range(len(board))
            for c in range(len(board))
            if board[r][c] == EMPTY}

def result(board, action):
    (r, c) = action
    if board[r][c] != EMPTY:
        raise Exception("Invalid move")
    new = copy.deepcopy(board)
    new[r][c] = player(board)
    return new

# ---- helpers ----
def has_k_in_line(line, k, p):
    cnt = 0
    for cell in line:
        if cell == p:
            cnt += 1
            if cnt >= k:
                return True
        else:
            cnt = 0
    return False

def winner(board, k):
    m = len(board)
    players = (X, O)

    for p in players:
        # rows
        for r in range(m):
            if has_k_in_line(board[r], k, p):
                return p

        # cols
        for c in range(m):
            col = [board[r][c] for r in range(m)]
            if has_k_in_line(col, k, p):
                return p

        # diagonals: \
        for sr in range(m):
            diag = []
            r, c = sr, 0
            while r < m and c < m:
                diag.append(board[r][c])
                r += 1; c += 1
            if len(diag) >= k and has_k_in_line(diag, k, p):
                return p

        for sc in range(1, m):
            diag = []
            r, c = 0, sc
            while r < m and c < m:
                diag.append(board[r][c])
                r += 1; c += 1
            if len(diag) >= k and has_k_in_line(diag, k, p):
                return p

        # anti-diagonals /
        for sr in range(m):
            diag = []
            r, c = sr, m - 1
            while r < m and c >= 0:
                diag.append(board[r][c])
                r += 1; c -= 1
            if len(diag) >= k and has_k_in_line(diag, k, p):
                return p

        for sc in range(m - 1):
            diag = []
            r, c = 0, sc
            while r < m and c >= 0:
                diag.append(board[r][c])
                r += 1; c -= 1
            if len(diag) >= k and has_k_in_line(diag, k, p):
                return p

    return None


def terminal(board, k):
    if winner(board, k):
        return True
    return all(cell != EMPTY for row in board for cell in row)

def utility(board, k):
    w = winner(board, k)
    if w == X: return 1
    if w == O: return -1
    if terminal(board, k): return 0
    return None
