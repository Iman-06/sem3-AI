actions = [
    (2, 0, "2M", 2),
    (0, 2, "2C", 2),
    (1, 0, "1M", 1),
    (0, 1, "1C", 1),
    (1, 1, "1M1C", 2)
]
def valid(state):
    m1, c1, b1 = state
    m2 = 3-m1
    c2 = 3-c1
    b2 = "R" if b1 == "L" else "L"
    if m1>3 or c1 >3 or m2 >3 or c2 >3:
        return False
    if m1 < 0 or m2 < 0 or c1 < 0 or c2 < 0:
        return False
    if b1 != "L" and b1 != "R":
        return False
    if (m1>0 and m1<c1 )or ( m2>0 and m2 < c2 ):
          return False
    return True
def successor(state):
    m1, c1, b1 = state
    states = []
    for (dm, dc, action, cost) in actions:
        if b1 == "R":
            new_state = (m1+dm, c1+dc, "L")
        else:
            new_state = (m1-dm, c1-dc, "R")
        if valid(new_state):
            states.append((new_state, action, cost))
    return states
def print_state(state):
    m1,c1,b1 = state
    m2 = 3-m1
    c2 = 3-c1
    b2 = "R" if b1 == "L" else "L"
    print(f"Left Bank: M->{m1}, C->{c1}, Boat->{b1} | Right Bank: M->{m2}, C->{c2}, Boat->{b2}")
def missionaryCannibalProblem(start = (3,3,"L"),goal =(0,0,"R") ):
    queue = [(start,[],0)] #state,path,cost
    visited = [start]
    while queue:
        state,path,cost = queue.pop() #can do both dfs n bfs
        if state==goal:
            return path,cost
        for next_state, action, step_cost in successor(state):
            if next_state not in visited:
                visited.append(next_state)
                queue.append((next_state, path + [(state, action, step_cost)], cost + step_cost))
    return None,None
def path_simulation(path):
    total_cost = 0
    print("Step | State (m,c,b) | Action | Step Cost | Running Cost")
    print("----------------------------------------------------------")
    step = 1
    for state, action, step_cost in path:
        total_cost += step_cost
        print(step, "|", state, "|", action, "|", step_cost, "|", total_cost)
        step += 1

    print("-----------------------------------------------")
    print("Total Moves:", len(path))
    print("Total Cost:", total_cost)


path, total_cost = missionaryCannibalProblem()

if path:
    print("Solution Path:")
    path_simulation(path)
else:
    print("No solution")

