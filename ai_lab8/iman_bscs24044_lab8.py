import heapq
nodes = ['A', 'B', 'C', 'D']
edges = [
    ('A', 'B', 4),
    ('A', 'C', 2),
    ('B', 'C', 5),
    ('B', 'D', 5),
    ('C', 'D', 1)
]
#heuristic = {'A': 7, 'B': 6, 'C': 2, 'D': 0}
heuristic = {'A': 1, 'B': 10, 'C': 5, 'D': 0}

start = 'A'
goal = 'D'
def uniform_cost_search(nodes, edges, start, goal):
    graph = {}
    for node in nodes:
        graph[node] = []
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))   
    frontier = [(0, start, [start])]  
    visited = set()
    while frontier:
        cost, current, path = heapq.heappop(frontier)
        if current in visited:
            continue
        visited.add(current)
        if current == goal:
            print("Goal Found")
            print("Path Taken:",path)
            print("Total Cost:", cost)
            return
        for neighbor, single_cost in graph[current]:
            if neighbor not in visited:
                new_cost = cost + single_cost
                new_path = path + [neighbor]
                heapq.heappush(frontier, (new_cost, neighbor, new_path))
    print("Goal Not Found")
def greedy_best_first_search(nodes, edges, start, goal, heuristic):
    graph = {}
    for node in nodes:
        graph[node] = []
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    frontier = [(heuristic[start], start, [start])] 
    visited = set()
    while frontier:
        h_value, current, path = heapq.heappop(frontier)
        if current in visited:
            continue
        visited.add(current)
        if current == goal:
            print("Goal Found")
            print("Path Taken:",path)
            print("Heuristic Cost:", h_value)
            return
        for neighbor, single_cost in graph[current]:
            if neighbor not in visited:
                heapq.heappush(frontier, (heuristic[neighbor]+h_value, neighbor, path + [neighbor]))
    print("Goal Not Found")
uniform_cost_search(nodes,edges,start,goal)
greedy_best_first_search(nodes,edges,start,goal,heuristic)