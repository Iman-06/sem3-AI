from collections import deque
import copy

VARIABLES = ["X1", "X2", "X3", "X4", "X5"]

initial_domains = {
    "X1": {"A", "C"},
    "X2": {"A"},
    "X3": {"B", "C"},
    "X4": {"B", "C"},
    "X5": {"A", "B"},
}

constraints = {("X1","X2"), ("X2","X3"), ("X2","X4"), ("X3","X4")}


def ac3(domains):
    queue = deque()
    for (a, b) in constraints:
        queue.append((a, b))
        queue.append((b, a))

    while queue:
        xi, xj = queue.popleft()

        removed_values = set()
        for v in domains[xi]:
            if not any(v != w for w in domains[xj]): #if v has no supporting value in xj
                removed_values.add(v)

        if removed_values:
            domains[xi] -= removed_values
            if len(domains[xi]) == 0:
                return False

            for (a, b) in constraints:
                if b == xi and a != xj:
                    queue.append((a, xi))

    return True


def is_consistent(assignment):
    for (a, b) in constraints:
        if a in assignment and b in assignment:
            if assignment[a] == assignment[b]:
                return False
    return True


def backtrack(assignment, domains):
    if len(assignment) == len(VARIABLES):
        return [assignment.copy()]
    for var in VARIABLES:
        if var not in assignment:
            break
    solutions = []
    for value in domains[var]:
        assignment[var] = value
        if is_consistent(assignment):
            solutions += backtrack(assignment, domains)
        del assignment[var]

    return solutions
def calculate_cost(assignment):
    if "X5" in assignment and assignment["X5"] == "B":
        return 1
    return 0
print("\nInitial Domains:")
for v in VARIABLES:
    print(v, initial_domains[v])
domains = copy.deepcopy(initial_domains)
ac3(domains)
print("\nDomains After AC-3:")
for v in VARIABLES:
    print(v, domains[v])
solutions = backtrack({}, domains)
for i, sol in enumerate(solutions, 1):
    print(f"Solution {i}: {sol}")
scored = [(calculate_cost(sol), sol) for sol in solutions]
min_cost = min(cost for cost, _ in scored)
optimal = [sol for (cost, sol) in scored if cost == min_cost]
print("\nMinimum Cost:", min_cost)
print("Optimal Solutions:")
for sol in optimal:
    print(sol)
