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
def single_hill_climb(grid):
    x, y = random.randint(0, 9), random.randint(0, 9)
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
def random_restart_hill_climb(grid, restarts=10):
    results = [single_hill_climb(grid) for i in range(restarts)]
    return results
single_result = single_hill_climb(grid)
random_results = random_restart_hill_climb(grid)
# Theory Qs Answer:
# Random restart hill climbing reduces the risk of getting stuck because it starts from many different random positions.
#If one start ends in a local maximum another might reach the global maximum.
#It increases the chances of finding the best overall solution instead of stopping early.
print("Single Hill Climb result:", single_result)
print("Random Restart results:", random_results)
print("Highest value found across restarts:", max(random_results))
