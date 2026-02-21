import random
print("========== Lab 3 Menu ==========")
print("1. Obstacle Avoidance (Simple Reflex Agent)")
print("2. Memory-based Navigation (Model-Based Reflex Agent)")
print("3. Grid-Based Treasure Hunt (Goal-Based Agent)")
print("4. Fire Escape Simulation (Reflex vs Model-Based)")
print("5. Ghost Evasion Game (Goal-Based Agent)")
print("6. Traffic Light Navigation (Simple Reflex Agent)")
print("7.  Corridor Patrol (Model-Based Reflex Agent)")
print("0. Exit")
print("===============================================")
choice = int(input("Enter the number of task you want to perform: "))
match choice:
    case 1:
        #TASK 1
        obstacle = []
        count = int(1)
        for i in range(10):
            random_ch = random.choice([True,False])
            obstacle.append(random_ch)
        for i in obstacle:
            print(f"Step {count}")
            if(i==True):
                print("Sensor input = True")
                print("Turn Right")
            else:
                print("Sensor input = False")
                print("Move Forward")
            count+=1

    case 2:
        #TASK 2
        obstacle = []
        for i in range(15):
            random_ch = random.choice([True,False])
            obstacle.append(random_ch)
        for i in range(15):
            if(i<3):
                continue
            print(f"Step {i}")
            if(obstacle[i]==True and obstacle[i-1] == True):
                print(f"{obstacle[i-2]}  {obstacle[i-1]}  {obstacle[i]}")
                print("Turn Left")
            elif(obstacle[i]==True):
                print(f"{obstacle[i-2]}  {obstacle[i-1]}  {obstacle[i]}")
                print("Turn Right")
            else:
                print(f"{obstacle[i-2]}  {obstacle[i-1]}  {obstacle[i]}")
                print("Move Forward")
    case 3:
        start_x = int(input("Enter x coordinate for starting position: "))
        start_y = int(input("Enter y coordinate for starting position: "))
        target_x = int(input("Enter x coordinate for target position: "))
        target_y = int(input("Enter y coordinate for target position: "))
        print(f" Start: ({start_x},{start_y})")
        print(f" Target: ({target_x},{target_y})")
        steps= int(0)
        if(start_x>4 or start_y>4 or target_x>4 or target_y>4 or start_x<0 or target_x<0 or start_y<0 or target_y<0):
            print("Invalid indices")
        else:

            while(True):
                if (start_x<target_x):
                    start_x+=1
                    steps+=1
                elif (start_x>target_x):
                    start_x-=1
                    steps+=1
                else:
                    break
                print(f"({start_x},{start_y})")
                
            while(True):
                if (start_y<target_y):
                    start_y+=1
                    steps+=1
                elif (start_y>target_y):
                    start_y-=1
                    steps+=1
                else:
                    break
                print(f"({start_x},{start_y})")
                
            print(f"Total steps: {steps}")   
    case 4:
        n = 5 
        trials = 10
        reflex_success = 0
        model_success = 0

        for _ in range(trials):
            fires = set()
            for _ in range(5):
                fires.add((random.randint(0, n-1), random.randint(0, n-1)))
            
            start = (0, 0)
            goal = (n-1, n-1)
            pos = start
            safe = True
            while pos != goal:
                if pos in fires:
                    safe = False
                    break
                if pos[0] < n-1 and pos[1] < n-1:
                    pos = (pos[0] + random.choice([0,1]), pos[1] + random.choice([0,1]))
                elif pos[0] < n-1:
                    pos = (pos[0] + 1, pos[1])
                else:
                    pos = (pos[0], pos[1] + 1)
            if safe and pos not in fires:
                reflex_success += 1
            pos = start
            safe = True
            visited = set()
            while pos != goal:
                if pos in fires:
                    safe = False
                    break
                visited.add(pos)
                if pos[1] < n-1 and (pos[0], pos[1]+1) not in fires and (pos[0], pos[1]+1) not in visited:
                    pos = (pos[0], pos[1]+1)
                elif pos[0] < n-1 and (pos[0]+1, pos[1]) not in fires and (pos[0]+1, pos[1]) not in visited:
                    pos = (pos[0]+1, pos[1])

                else:
                    safe = False
                    break
            if safe and pos not in fires:
                model_success += 1
        print("Reflex Agent")
        print(f"{reflex_success} / {trials} simulations")
        print("Model-Based Agent")
        print(f"{model_success} / {trials} simulations")
    case 5:
        n = 5  
        robot_x, robot_y = 0, 0
        ghost_x, ghost_y = n-1, n-1
        goal_x, goal_y = n-1, n-1

        robot_path = [(robot_x, robot_y)]
        ghost_path = [(ghost_x, ghost_y)]
        all_moves = [(1,0), (-1,0), (0,1), (0,-1)]
        while True:
            if robot_y < n-1:      
                robot_y += 1
            elif robot_x < n-1:   
                robot_x += 1
            robot_path.append((robot_x, robot_y))
            if (robot_x, robot_y) == (goal_x, goal_y):
                status = "Robot Reached Goal Safely"
                break
        
            moves = []
            if ghost_x > robot_x:
                moves.append((-1, 0))   
              
            if ghost_y > robot_y:
                moves.append((0, -1))   
          

            if moves:
                dx, dy = random.choice(moves)
                ghost_x += dx
                ghost_y += dy
            ghost_path.append((ghost_x, ghost_y))

            if (robot_x, robot_y) == (ghost_x, ghost_y):
                status = "Ghost Caught the Robot"
                break

        print("Robot Path:")
        for step in robot_path:
            print(step, end=" -> ")
        print()
        print("Ghost Path:")
        for step in ghost_path:
            print(step, end=" -> ")
        print()
        print("Status:", status)
    case 6:
        random_inputs=[]
        for i in range (10):
            traffic_lights = random.choice(['Red', 'Green' , 'Yellow'])
            random_inputs.append(traffic_lights)
        step=int(1)
        for i in random_inputs:
            if(i=='Red'):
                print(f"{step}")
                print(f" {i} Stop")
            elif(i=='Green'):
                print(f"{step}")
                print(f" {i} Move Foward")
            else:
                print(f"{step}")
                print(f" {i} Slow Down")
            step+=1
    case 7:
        sensor = []
        for i in range(15):
            random_ch = random.choice(["Clear","Slippery", "Obstacle"])
            sensor.append(random_ch)
        for i in range(15):
            print(f"Step {i}")
            if(sensor[i]=="Slippery" and sensor[i-1] == "Slippery"):
                print(f"{sensor[i-1]}  {sensor[i]}")
                print("Stay in place")
            elif(sensor[i]=="Clear"):
                print(f"{sensor[i-1]}  {sensor[i]}")
                print("Move Forward")
            elif(sensor[i]=="Obstacle"):
                print(f"{sensor[i-1]}  {sensor[i]}")
                print("Turn")
            else:
                print(f"{sensor[i-1]}  {sensor[i]}")
                print("Move Forward")

    case _:
        print ("Invalid Case")