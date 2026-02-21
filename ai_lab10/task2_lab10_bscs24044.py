import random
import copy
plateau_grid = [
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

rows, cols = len(plateau_grid), len(plateau_grid[0])
for i in range(3, 7):         
    for j in range(3, 7):     
        plateau_grid[i][j] = 70
def get_neighbors(x, y):
    moves = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
    valid = [(i, j) for i, j in moves if 0 <= i < rows and 0 <= j < cols]
    return valid
def steepest_ascent(grid):
    x, y = random.randint(3, 7), random.randint(3, 7)
    current = grid[x][y]
    
    while True:
        neighbors = get_neighbors(x, y)
        best_neighbor = max(neighbors, key=lambda pos: grid[pos[0]][pos[1]])
        best_value = grid[best_neighbor[0]][best_neighbor[1]]
        if best_value > current:
            x, y = best_neighbor
            current = best_value
        else:
            break
    return current
def hill_climb_sideways(grid, max_sideways=5):
    x, y = random.randint(3, 6), random.randint(3, 6)
    current = grid[x][y]
    sideways_moves = 0
    
    while True:
        neighbors = get_neighbors(x, y)
        best_neighbor = max(neighbors, key=lambda pos: grid[pos[0]][pos[1]])
        best_value = grid[best_neighbor[0]][best_neighbor[1]]
        
        if best_value > current:
            x, y = best_neighbor
            current = best_value
            sideways_moves = 0 
        elif best_value == current and sideways_moves < max_sideways:
            x, y = best_neighbor
            sideways_moves += 1
        else:
            break  
    return current

# Theory Qs Answer:
# A plateau represents a region where changing parameters doesn’t improve performance meaning all results look equally good or bad.
# In real world AI problems an example might be that the algorithm can’t tell which direction improves the model.

print("Steepest-Ascent result:", steepest_ascent(plateau_grid))
print("Hill Climbing with Sideways Moves result:", hill_climb_sideways(plateau_grid))
