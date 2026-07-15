from pyamaze import maze, agent, COLOR, textLabel
from queue import PriorityQueue

def heuristic(cell1, cell2):
    x1, y1 = cell1
    x2, y2 = cell2
    return abs(x1 - x2) + abs(y1 - y2)

def AStar(m):
    start = (m.rows, m.cols)
    goal = (1, 1)

    open_set = PriorityQueue()
    open_set.put((0, start))

    came_from = {}

    g_score = {cell: float('inf') for cell in m.grid}
    g_score[start] = 0

    f_score = {cell: float('inf') for cell in m.grid}
    f_score[start] = heuristic(start, goal)

    search_path = []

    while not open_set.empty():
        current = open_set.get()[1]
        search_path.append(current)

        if current == goal:
            break

        for d in 'ESNW':
            if m.maze_map[current][d]:
                if d == 'E':
                    child = (current[0], current[1] + 1)
                elif d == 'W':
                    child = (current[0], current[1] - 1)
                elif d == 'N':
                    child = (current[0] - 1, current[1])
                else:
                    child = (current[0] + 1, current[1])

                temp_g = g_score[current] + 1
                temp_f = temp_g + heuristic(child, goal)

                if temp_f < f_score[child]:
                    g_score[child] = temp_g
                    f_score[child] = temp_f
                    open_set.put((temp_f, child))
                    came_from[child] = current

    forward_path = {}
    cell = goal

    while cell != start:
        forward_path[came_from[cell]] = cell
        cell = came_from[cell]

    return search_path, forward_path

# Create Maze
m = maze(15, 15)
m.CreateMaze(loopPercent=20)

searchPath, finalPath = AStar(m)

textLabel(m, 'A Star Search Length', len(searchPath))
textLabel(m, 'A Star Path Length', len(finalPath) + 1)

searchAgent = agent(m, footprints=True, color=COLOR.yellow, filled=True)
pathAgent = agent(m, footprints=True, color=COLOR.blue, filled=True)

searchDict = {}
for i in range(len(searchPath) - 1):
    searchDict[searchPath[i]] = searchPath[i + 1]

m.tracePath({searchAgent: searchDict}, delay=40)
m.tracePath({pathAgent: finalPath}, delay=40)

m.run()