def dfs(start, edge):
    visited = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.append(node)
            neighbours = edge[ord(node) - ord("A")]
            for neighbour in reversed(neighbours):
                if neighbour not in visited:
                    stack.append(neighbour)
    return visited

edge =[
            ["B", "C"],                # neighbours of A 
            ["A", "D", "E"],        # neighbours of B
            ["A", "F"],	       # neighbours of C
            ["B"],		       # neighbours of D
            ["B"],		       # neighbours of E
            ["C"]		       # neighbours of F
   ]

start = "A"
print(dfs(start,edge))
def isSafe(board,row,col):
    if not board:
        return True
    for i in range(row):
        colQueen = board[i]
        if colQueen == col or abs(colQueen - col) == abs(i - row):
            return False
    return True
def printBoard(board):
    for i in range(len(board)):
        line = ""
        for j in range(len(board)):
            if(board[i]==j):
                line += "Q "
            else:
                line += ". "
        print(line)
    print()
def solveNQueens(n):
        stack = [(0,[])]
        while stack:
            current_row, board = stack.pop()
            if current_row == n:
                print("Board: ",board)
                printBoard(board)
                return
            for column in range(n):
                if isSafe(board,current_row,column):
                    stack.append((current_row+1,board+[column]))
        print("No solution")           
solveNQueens(16)
