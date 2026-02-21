import heapq
import math
grid_size = 10
start = (0, 0)
goal = (9, 9)
init_penalties = {(2, 3): 5,
    (4, 5): 10,
    (6, 7): math.inf,
    (8, 2): 7
}
def cell_cost(cell):
    return init_penalties.get(cell, 1)
def move_cost(current, neighbor):
    cx, cy = current
    nx, ny = neighbor
    if init_penalties.get(neighbor, 1) == math.inf:
        return math.inf

    current_cost = cell_cost(current)
    neighbor_cost = cell_cost(neighbor)
    if abs(cx - nx) == 1 and abs(cy - ny) == 1:
        return math.sqrt(2) * ((current_cost + neighbor_cost) / 2)
    else:
       return neighbor_cost
def path_cost(path):
    total_cost = 0
    for i in range(len(path) - 1):
        total_cost += move_cost(path[i], path[i + 1])
    return total_cost
def reconstruct_path(came_from, current):
    total_path = [current]
    while current in came_from:
        current = came_from[current]
        total_path.append(current)
    return total_path[::-1]
def heuristic(cell, goal):
    x,y = cell
    gx,gy = goal
    return math.sqrt((x - gx) ** 2 + (y - gy) ** 2) * cell_cost(cell)
def a_star_search(start, goal):
    q = []
    heapq.heappush(q, (heuristic(start, goal), 0, start))
    came_from = {}
    g_score = {start: 0}
    step = 0
    directions = [(-1, -1), (-1, 0), (-1, 1),(0, -1),(0, 1),(1, -1), (1, 0), (1, 1)]
    while q:
        step += 1
        expanded_nodes = []
        _, current_g, current = heapq.heappop(q)
        if current == goal:
            path =  reconstruct_path(came_from, current)
            return path,step
        for dx, dy in directions:
            neighbor = (current[0] + dx, current[1] + dy)
            if 0 <= neighbor[0] < grid_size and 0 <= neighbor[1] < grid_size:
                if cell_cost(neighbor) == math.inf:
                    continue
                tentative_g_score = current_g + move_cost(current, neighbor)
                if tentative_g_score < g_score.get(neighbor, math.inf):
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g_score
                    f_score = tentative_g_score + heuristic(neighbor, goal)
                    heapq.heappush(q, (f_score, tentative_g_score, neighbor))
                    expanded_nodes.append(neighbor)
        print(f"Step {step}: Expanded nodes: {expanded_nodes}")
    return None, step
path, steps = a_star_search(start, goal)
if path:
    print("Path found:", path)
    print("Total path cost:", path_cost(path))
    print("Steps taken:", steps)
else:
    print("No path found.")
print("After dynamic changes:")
init_penalties[(5, 5)] = 20
path2 , steps2 = a_star_search(start, goal)
if path:    
    print("Path found:", path2)
    print("Total path cost:", path_cost(path2))
    print("Steps taken:", steps2)
else:
    print("No path found.")