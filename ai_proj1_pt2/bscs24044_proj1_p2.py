import math
def print_board(board):
    print("\nCurrent Board:")
    for row in board:
        print(" | ".join(row))
    print()

def is_full(board):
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
    if score!= 0:
        return score
    if is_full(board):
        return 0
    if isMaximizing:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = 'X'
                    value = minimax(board, depth + 1, False)
                    board[i][j] = '-'
                    best = max(best, value)
        return best
    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = 'O'
                    value = minimax(board, depth + 1, True)
                    board[i][j] = '-'
                    best = min(best, value)
        return best
def alphabeta(board, depth, alpha, beta, isMaximizing, prune_counter):
    score = check_winner(board)
    if score != 0:
        return score, prune_counter
    if is_full(board):
        return 0, prune_counter

    if isMaximizing:
        best = -math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = 'X'
                    value, prune_counter = alphabeta(board, depth + 1, alpha, beta, False, prune_counter)
                    board[i][j] = '-'
                    best = max(best, value)
                    alpha = max(alpha, best)
                    if beta <= alpha: 
                        prune_counter += 1
                        break
        return best, prune_counter

    else:
        best = math.inf
        for i in range(3):
            for j in range(3):
                if board[i][j] == '-':
                    board[i][j] = 'O'
                    value, prune_counter = alphabeta(board, depth + 1, alpha, beta, True, prune_counter)
                    board[i][j] = '-'
                    best = min(best, value)
                    beta = min(beta, best)
                    if beta <= alpha:  
                        prune_counter += 1
                        break
        return best, prune_counter
def find_best_move(board, use_alphabeta=False):
    best_value = -math.inf
    best_move = (-1, -1)
    prune_counter = 0

    for i in range(3):
        for j in range(3):
            if board[i][j] == '-':
                board[i][j] = 'X'
                if use_alphabeta:
                    move_value, prune_counter = alphabeta(board, 0, -math.inf, math.inf, False, prune_counter)
                else:
                    move_value = minimax(board, 0, False)
                board[i][j] = '-'
                if move_value > best_value:
                    best_value = move_value
                    best_move = (i, j)

    if use_alphabeta:
        print(f"Alpha-Beta pruned {prune_counter} branches.")
    return best_move
def main():
    board = [['-','-','-'],
             ['-','-','-'],
             ['-','-','-']]

    print("Choose mode:")
    print("1. You vs AI (Minimax)")
    print("2. You vs AI (Alpha-Beta)")
    mode = input("Enter choice (1 or 2): ").strip()

    print_board(board)

    while True:
        print("Your turn (O). Enter row and column (0-2):")
        try:
            r, c = map(int, input("Row Col: ").split())
        except ValueError:
            print("Invalid input. Enter two numbers separated by space.")
            continue
        if not (0 <= r < 3 and 0 <= c < 3) or board[r][c] != '-':
            print("Invalid move. Try again.")
            continue

        board[r][c] = 'O'
        print_board(board)

        if check_winner(board) == -1:
            print("You win!")
            break
        if is_full(board):
            print("It's a draw!")
            break

        print("AI is thinking...")
        use_ab = (mode == '2')
        move = find_best_move(board, use_alphabeta=use_ab)
        print(f"AI chooses: Row {move[0]}, Col {move[1]}")
        board[move[0]][move[1]] = 'X'
        print_board(board)

        if check_winner(board) == 1:
            print("AI (X) wins!")
            break
        if is_full(board):
            print("It's a draw!")
            break
if __name__ == "__main__":
    main()
