import heapq

def manhattan_distance(state, goal):
    x1, y1 = state
    x2, y2 = goal
    h = abs(x1 - x2) + abs(y1 - y2)
    return h

# Grid definition
grid = [
['S', '.', '.', '.'],
['#', '#', '.', '#'],
['.', '.', '.', 'G']
]
rows = len(grid) #3
cols = len(grid[0]) #4

# Locate start and goal
for i in range(rows):
    for j in range(cols):
        if grid[i][j] == 'S':
            start = (i, j)
        if grid[i][j] == 'G':
            goal = (i, j)
            
# Moves: Right, Down, Left, Up
moves = [(0,1,"Right"), (1,0,"Down"), (0,-1,"Left"), (-1,0,"Up")]
# Priority queue elements: (f(n), g(n), state)
frontier = []
heapq.heappush(frontier, (manhattan_distance(start, goal), 0, start))
# frontier= (f=h,g,start)
visited = set()
step = 0
print("Start:", start)
print("Goal:", goal)
path=[]
while frontier:
    step += 1
    print(f"\n--- Step {step} ---")
    print("Frontier:")
    for item in frontier:
        print(item)

    f, g, current = heapq.heappop(frontier)
    print(f"\nExpanding {current}")
    path.append(current)
    print(f"g(n) = {g}, h(n) = {manhattan_distance(current, goal)}, f(n) = {f}")
    # Goal test
    if current == goal:
        print("\nGoal reached!")
        print("Total cost:", g)
        print(f"Path: {path}")
        break   
    if current in visited:
        continue
    visited.add(current)
    x, y = current
    print("Allowed movements:")
    for dx, dy , action in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < rows and 0 <= ny < cols:
            if ((nx, ny) not in visited) and grid[nx][ny]!='#':
                new_g = g + 1
                new_h = manhattan_distance((nx, ny), goal)
                new_f = new_g + new_h
                print(f"to {action} =>{(nx, ny)}:")
                print(f" g = {new_g}, h = {new_h}, f = {new_f}")
                print("____________________")
                heapq.heappush(frontier, (new_f, new_g, (nx, ny)))
