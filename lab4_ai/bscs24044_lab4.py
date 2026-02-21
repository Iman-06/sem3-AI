import math
print("      LAB MENU      ") 
print("1. Utility-Based Grid Agent")
print("2. Learning Agent (Smart Navigator)")
print("3. Delivery Drone with Battery + Utility")
print("4. Smart Music Playlist Agent")
print("5. Smart Vacuum Cleaner Agent")
print("6. Smart Personal Fitness Coach Agent")
print("0. Exit")
choice = int(input("Enter your choice (0-6): "))
match choice:
    case 1:
        def get_action(current, target):
            x, y = current
            tx, ty = target
            moves = {
                "Up":    (x-1, y),
                "Down":  (x+1, y),
                "Left":  (x, y-1),
                "Right": (x, y+1)
            }
            def utility(pos):
                if pos == target:
                    return 50
                elif abs(pos[0]-tx) + abs(pos[1]-ty) < abs(x-tx) + abs(y-ty):
                    return 10
                else:
                    return -5

            best_action = None
            best_score = None

            for action, pos in moves.items():
                score = utility(pos)
                if best_score is None or score > best_score:
                    best_score = score
                    best_action = (action, pos, score)

            return best_action

        def utility_grid_agent(start, target):
            position = start
            cumulative_utility = 0
            step = 1
            print("Step | Position | Action | Utility | Cumulative Utility")
            while position != target:
                action, new_pos, utility = get_action(position, target)
                cumulative_utility += utility
                print(f"{step}  |  {position}  |  {action}  |  {utility}  |  {cumulative_utility}")
                position = new_pos
                step += 1
                print_grid(position, target)
            print(f"{step}  |  {position}  |  Reached  |  50  |  {cumulative_utility}")
        def print_grid(position, target, size=(5,5)):
            grid = []
            for i in range(size[0]):
                row = []
                for j in range(size[1]):
                    if (i, j) == position:
                        row.append("A")
                    elif (i, j) == target:
                        row.append("T")
                    else:
                        row.append(".")
                grid.append(" ".join(row))
            print("\n".join(grid))
            print()
        utility_grid_agent((1,1),(4,4))
    case 2:
        import math

        def distance(a, b): 
            return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

        def get_action(current, target, bad_cells, size=5):
            x, y = current; tx, ty = target
            moves = {"Up":[x-1,y], "Down":[x+1,y], "Left":[x,y-1], "Right":[x,y+1]}
            old_d = distance(current, target)
            best = (None, None, 0)
            for act, pos in moves.items():
                if not (0 <= pos[0] < size and 0 <= pos[1] < size):  
                    continue
                base = 50 if pos == target else (10 if distance(pos, target) < old_d else -5)
                penalty = -5 if pos in bad_cells else 0
                score = base + penalty
                if score > best[2]:
                    best = (act, pos, score)
            return best 
        def print_grid(position, target, bad_cells, size=5):
            grid = []
            for i in range(size):
                row = []
                for j in range(size):
                    cell = [i, j]
                    if cell == position: row.append("D")
                    elif cell == target: row.append("T")
                    elif cell in bad_cells: row.append("X")
                    else: row.append(".")
                grid.append(" ".join(row))
            print("\n".join(grid)); print()

        def utility_grid_agent(start, target, bad_cells, size=5):
            position = start; cumulative = 0; step = 1; negative_visited = []
            print("Step | Position | Action | Utility | Cumulative")
            print_grid(position, target, bad_cells, size)

            while position != target and step < 100:
                action, new_pos, utility = get_action(position, target, bad_cells, size)
                cumulative += utility
                position = new_pos
                if position in bad_cells and position not in negative_visited:
                    negative_visited.append(position)
                print(f"{step} | {str(position)}| {action}| {utility}| {cumulative}")
                print_grid(position, target, bad_cells, size)
                step += 1

            if position == target:
                print(f"{step} | {str(position)}| Reached| 50     | {cumulative}")
            print("Negative visited list:", negative_visited)
        bad_cells = [[1,2],[2,2],[0,3],[0,1],[1,0]]  
        utility_grid_agent(start=[0,0], target=[4,4], bad_cells=bad_cells,size=5)
    case 3:
        def distance(a, b):
            return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

        def get_action(current, target, battery, grid_size=5):
            x, y = current
            tx, ty = target
            moves = {
                "Up":    (x-1, y),
                "Down":  (x+1, y),
                "Left":  (x, y-1),
                "Right":  (x, y+1) }
            if battery == 0:
                return "Recharge", current, -5
            best_action, best_pos, best_score = None, None,0
            old_dist = distance(current, target)

            for action, pos in moves.items():
                if not (0 <= pos[0] < grid_size and 0 <= pos[1] < grid_size):
                    continue
                new_dist = distance(pos, target)
                if new_dist < old_dist:
                    score = 10
                else:
                    score = -10
                if score > best_score:
                    best_action, best_pos, best_score = action, pos, score

            return best_action, best_pos, best_score

        def print_grid(position, target, size=5):
            grid = []
            for i in range(size):
                row = []
                for j in range(size):
                    if (i, j) == position:
                        row.append("D")
                    elif (i, j) == target:
                        row.append("T")
                    else:
                        row.append(".")
                grid.append(" ".join(row))
            print("\n".join(grid))
            print()
        def utility_grid_agent(start, target, grid_size=5, battery_cap=5):
            position = start
            battery = battery_cap
            cumulative_utility = 0
            step = 1

            print(f"{'Step'}  {'Position'}  {'Action'}  {'Battery'}  {'Utility'}  {'Cumulative'}")
            print_grid(position, target, grid_size)

            while position != target:
                action, new_pos, utility = get_action(position, target, battery, grid_size)

                if action == "Recharge":
                    battery = battery_cap
                else:
                    battery -= 1
                    position = new_pos

                cumulative_utility += utility

                print(f"{step}   {position}   {action}   {battery}   {utility}   {cumulative_utility}")
                print_grid(position, target, grid_size)

                step += 1

            print("Target reached!")

        utility_grid_agent((0,0),(4,4))
    case 4:
        class MusicAgent:
            def __init__(self,songs):
                self.history = {song: {"plays": 0,"replays": 0, "skips": 0, "utility": 0} for song in songs}
            def give_feedback(self,song,action):
                if song not in self.history:
                    print(f"Song '{song}' not found in the history.")
                    return
                self.history[song]["plays"] += 1
                if action == "replayed":
                    self.history[song]["replays"] += 1
                    self.history[song]["utility"] += 30
                elif action == "skip":
                    self.history[song]["skips"] += 1
                    self.history[song]["utility"] -= 10
                elif action == "fully listened":
                    self.history[song]["utility"] += 20
                elif action == "partially listened":
                    self.history[song]["utility"] += 5
                else:
                    print(f"Unknown action:{action}")
            def recommend_song(self):
                best_song = None
                best_utility = None
                for song, data in self.history.items():
                    if  best_utility is None or data["utility"] > best_utility:
                        best_utility = data["utility"]
                        best_song = song
                return best_song if best_song else "No songs available"
            def show_history(self):
                for song, data in self.history.items():
                    print(f"Song: {song}, Plays: {data['plays']}, Replays: {data['replays']}, Skips: {data['skips']}, Utility: {data['utility']}")
        songs = ["Song A", "Song B", "Song C"]
        agent = MusicAgent(songs)

        while True:
            song = input("\nEnter song name (or 'quit' to stop): ")
            if song.lower() == "quit":
                break
            action = input("Enter action (replayed / skip / fully listened / partially listened): ")
            agent.give_feedback(song, action)
            agent.show_history()
    case 5:
        def print_grid(grid_size, dirty_cells, cleaned, agent_pos):
            for i in range(grid_size[0]):
                row = ""
                for j in range(grid_size[1]):
                    cell = (i, j)
                    if cell == agent_pos:
                        row += "A "
                    elif cell in dirty_cells and cell not in cleaned:
                        row += "D "
                    else:
                        row += ". "
                print(row)
            print()
        def run(grid_size, dirty_cells, start_pos):
            cleaned = set()
            pos = start_pos
            cumulative_utility = 0
            steps = []

            while len(cleaned) < len(dirty_cells):
                if pos in dirty_cells and pos not in cleaned:
                    utility = 20
                    action = "Clean"
                    cumulative_utility += utility
                    cleaned.add(pos)

                else:
                    next_dirty = None
                    for d in dirty_cells:
                        if d not in cleaned:
                            next_dirty = d
                            break

                    if next_dirty:
                        if pos[0] < next_dirty[0]:
                            new_pos = (pos[0] + 1, pos[1])
                        elif pos[0] > next_dirty[0]:
                            new_pos = (pos[0] - 1, pos[1])
                        elif pos[1] < next_dirty[1]:
                            new_pos = (pos[0], pos[1] + 1)
                        else:
                            new_pos = (pos[0], pos[1] - 1)
                        pos = new_pos

                        if pos in dirty_cells and pos not in cleaned:
                            utility = 20
                            action = "Clean"
                            cleaned.add(pos)
                        else:
                            utility = -10
                            action = "Move Back"

                        cumulative_utility += utility

                    else:
                        utility = -5
                        action = "Idle"
                        cumulative_utility += utility

                steps.append([len(steps)+1, pos, action, utility, cumulative_utility])
                print(f"{len(steps)} | {pos} | {action} | {utility} | {cumulative_utility}")
                print_grid(grid_size, dirty_cells, cleaned, pos)

            return steps

        def print_steps(steps):
            print("Step  Position   Action       Utility   Cumulative Utility")
            for s in steps:
                print(f"{s[0]} {str(s[1])} {s[2]} {s[3]} {s[4]}")
        grid_size = (3, 3)
        dirty_cells = [(0,0), (0,2), (2,1)]
        start_pos = (0,0)

        print("Initial room state:")
        print_grid(grid_size, dirty_cells, set(), start_pos)

        steps = run(grid_size, dirty_cells, start_pos)
        print_steps(steps)
    case 6:
        def fitness_coach(days, exercises, user_history):
            recommendations = []
            cumulative_utility = 0
            last_exercise = int(exercises[0].split()[0]) 
            for day in range(1, days + 1):
                rec = f"{last_exercise} push-ups"
                response = input(f"Day {day}: Can you do {last_exercise} push-ups? (yes/no): ").strip().lower()

                if response == "yes":
                    feedback = "Completed"
                    utility = 20
                    last_exercise += 2 
                else:
                    feedback = "Skipped"
                    utility = -15
                    last_exercise = max(1, last_exercise - 3)  
                cumulative_utility += utility
                user_history.append([rec, feedback])
                recommendations.append([day, rec, feedback, utility, cumulative_utility])
            print("\nDay | Plan        | Feedback   | Utility | Cumulative Utility")
            for r in recommendations:
                print(f"{r[0]}   | {r[1]} | {r[2]} | {r[3]} | {r[4]}")
        days = 3
        exercises = ["10 push-ups", "20 push-ups"]
        user_history = []
        fitness_coach(days, exercises, user_history)
    case _:
        print("Exiting...")
    