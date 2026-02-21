import random
grid = [
  [45, 67, 34, 56, 78, 89, 23, 12, 90, 99],
  [32, 76, 54, 21, 43, 65, 87, 10, 98, 44],
  [19, 10, 95, 47, 29, 81, 52, 14, 73, 28],
  [63, 27, 84, 59, 38, 72, 46, 25, 61, 17],
  [48, 53, 16, 69, 82, 24, 74, 39, 55, 10],
  [91, 37, 75, 10, 58, 15, 64, 49, 26, 83],
  [22, 88, 41, 36, 62, 93, 18, 57, 10, 77],
  [51, 13, 66, 20, 79, 42, 85, 31, 94, 29],
  [10, 96, 30, 71, 11, 33, 50, 68, 40, 86],
  [35, 49, 60, 80, 10, 20, 70, 97, 12, 63]
]

rows, cols = len(grid), len(grid[0])
def get_neighbors(x, y, step=1):
    moves = [(x-step, y), (x+step, y), (x, y-step), (x, y+step)]
    return [(i, j) for i, j in moves if 0 <= i < rows and 0 <= j < cols]
def simple_hill_climb():
    x, y = random.randint(0, 9), random.randint(0, 9)
    current = grid[x][y]
    
    while True:
        neighbors = get_neighbors(x, y)
        best_neighbor = max(neighbors, key=lambda pos: grid[pos[0]][pos[1]])
        
        if grid[best_neighbor[0]][best_neighbor[1]] > current:
            x, y = best_neighbor
            current = grid[x][y]
        else:
            break  
    return current
def adaptive_hill_climb():
    x, y = random.randint(0, 9), random.randint(0, 9)
    current = grid[x][y]
    step = 1
    
    while True:
        neighbors = get_neighbors(x, y, step)
        if not neighbors:
            break
        
        best_neighbor = max(neighbors, key=lambda pos: grid[pos[0]][pos[1]])
        best_value = grid[best_neighbor[0]][best_neighbor[1]]
        
        if best_value > current:
            x, y = best_neighbor
            current = best_value
            step = min(step + 1, 3)  
        else:
            step = max(1, step - 1) 
            if step == 1:
                break 
    return current
#Theory Qs Answer:
#Fixed-step hill climbing is unstable on ridges which are long narrow high areas because using one constant step size can make it jump off narrow peaks or move too slowly.
#Adaptive step size changes the step based on progress it is bigger when improving and smaller when not.
print("Simple Hill Climbing result:", simple_hill_climb())
print("Adaptive Hill Climbing result:", adaptive_hill_climb())
