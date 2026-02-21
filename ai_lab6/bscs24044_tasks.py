edge = [
            ["B", "C"],                # neighbours of A 
            ["A", "D", "E"],        # neighbours of B
            ["A", "F"],	       # neighbours of C
            ["B"],		       # neighbours of D
            ["B"],		       # neighbours of E
            ["C"]		       # neighbours of F
   ]
Start = "A"
def bfs(Edge, Start):
    visited = []
    queue = [Start]
    while queue:
        node = queue.pop(0)
        if node not in visited:
            visited.append(node)
            neighbours = Edge[ord(node) - ord('A')]
            for neighbour in neighbours:
                if neighbour not in visited:
                    queue.append(neighbour)
    return visited
print(bfs(edge, Start))
def rowFromBottom(state):
    idx = state.index(0)
    if idx in [0, 1]:
        return 2
    else:
        return 1
def isSolvable(state):
    inv_count = 0
    array = [num for num in state if num != 0]
    for i in range(3):
        for j in range(i+1,3):
            if array[i]>array[j]:
                inv_count += 1
    row_from_bottom = rowFromBottom(state)
    return (inv_count + row_from_bottom) % 2 == 1
def validMoves(state):
    index = state.index(0)
    moves = []
    if index == 0:
        moves = [1, 2]
    elif index == 1:
        moves = [0, 3]
    elif index == 2:
        moves = [0, 3]
    elif index == 3:
        moves = [1, 2]
    return moves
def printState(state):
    print(f"{state[0]} {state[1]}")
    print(f"{state[2]} {state[3]}")
    print()
def solvePuzzle(state):
    if not isSolvable(state):
        return "This puzzle is not solvable"
    print("This puzzle is solvable")
    queue = [(state, [])]
    visited = set()
    while queue:
        current_state, path = queue.pop(0)
        if current_state == [1,2,3,0]:
            for step in path + [current_state]:
                printState(step)
            return
        visited.add(tuple(current_state))
        for move in validMoves(current_state):
            new_state = current_state[:]
            idx = current_state.index(0)
            new_state[idx], new_state[move] = new_state[move], new_state[idx]
            if tuple(new_state) not in visited:
                queue.append((new_state, path + [new_state]))
    return "No solution found"
state = (0,3,2,1)
list_state = list(state)
solvePuzzle(list_state)