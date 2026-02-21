import math
board = [
    ['X', 'O', '-'],
    ['-', 'X', 'O'],
    ['-', '-', '-']
]
def isFull(board):
    for row in board:
        for cell in row:
            if cell == '-':
                return False
    return True
def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] != '-':
            return +1 if board[i][0] == 'X' else -1
    for i in range(3):
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] != '-':
            return +1 if board[0][i] == 'X' else -1
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != '-':
        return +1 if board[0][0] == 'X' else -1
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] != '-':
        return +1 if board[0][2] == 'X' else -1
    return 0
def minimax(board, depth, isMaximizing):
    score = check_winner(board)
    if score == 1:
        return score - depth 
    if score == -1:
        return score 
    if isFull(board):
        return 0
    if isMaximizing:
        bestScore = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = 'X'
                    currentScore = minimax(board, depth + 1, False)
                    board[i][j] = '-'
                    bestScore = max(bestScore, currentScore)

        return bestScore
    else:
        bestScore = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = 'O'
                    currentScore = minimax(board, depth + 1, True)
                    board[i][j] = '-'
                    bestScore = min(bestScore, currentScore)
                   
        return bestScore
def findBestMove(board):
    bestValue = -math.inf
    bestMove = (-1, -1)
    for i in range(3):
        for j in range(3):
            if board[i][j] == '-':
                board[i][j] = 'X'
                moveValue = minimax(board, 0, False)
                board[i][j] = '-'
                if moveValue > bestValue:
                    bestMove = (i, j)
                    bestValue = moveValue

    print(f"\nBest Move for X: {bestMove} with score {bestValue}")
    return bestMove
def print_board(board):
    for row in board:
        print(' '.join(row))
print("Initial Board:")
print_board(board)

best_move = findBestMove(board)
board[best_move[0]][best_move[1]] = 'X'

print("\nBoard after X's best move:")
print_board(board)
