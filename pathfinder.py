from collections import deque
import config
import random

def bfs(start, goal, grid):
    # get x, y of character in relation to grid
    x, y = start[0], start[1]

    queue = deque([(x, y)])
    came_from = {(x, y): None}

    while queue:
        current = queue.popleft()

        if current == goal:
            break

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # left, right, up, down
        directions = random.sample(directions, len(directions))  # shuffle directions to add randomness
        for dx, dy in directions:
            neighbor = (current[0] + dx, current[1] + dy)

            if 0 <= neighbor[0] < config.world_size[0] and 0 <= neighbor[1] < config.world_size[1]:
                if grid[neighbor[1]][neighbor[0]] == 0 and neighbor not in came_from:
                    queue.append(neighbor)
                    came_from[neighbor] = current

    if goal not in came_from:
        return []

    # reconstruct path
    current = goal
    path = []
    while current is not None:
        path.append(current)
        current = came_from[current]
    return path[::-1]  # return reversed path

def dfs(start, goal, grid):
    # get x, y of character in relation to grid
    x, y = start[0], start[1]

    stack = [(x, y)]
    came_from = {(x, y): None}

    while stack:
        current = stack.pop()

        if current == goal:
            break

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # left, right, up, down
        directions = random.sample(directions, len(directions))  # shuffle directions to add randomness
        for dx, dy in directions:
            neighbor = (current[0] + dx, current[1] + dy)

            if 0 <= neighbor[0] < config.world_size[0] and 0 <= neighbor[1] < config.world_size[1]:
                if grid[neighbor[1]][neighbor[0]] == 0 and neighbor not in came_from:
                    stack.append(neighbor)
                    came_from[neighbor] = current

    if goal not in came_from:
        return []

    # reconstruct path
    current = goal
    path = []
    while current is not None:
        path.append(current)
        current = came_from[current]
    return path[::-1]  # return reversed path

def manhattan_distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_star(start, goal, grid):
    open_set = {start}
    came_from = {start: None}
    g_score = {start: 0}
    f_score = {start: manhattan_distance(start, goal)}

    while open_set:
        current = min(open_set, key=lambda x: f_score.get(x, float('inf')))

        if current == goal:
            # reconstruct path
            path = []
            while current is not None:
                path.append(current)
                current = came_from[current]
            return path[::-1]  # return reversed path

        open_set.remove(current)

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # left, right, up, down
        directions = random.sample(directions, len(directions))  # shuffle directions to add randomness
        for dx, dy in directions:
            neighbor = (current[0] + dx, current[1] + dy)

            if 0 <= neighbor[0] < config.world_size[0] and 0 <= neighbor[1] < config.world_size[1]:
                if grid[neighbor[1]][neighbor[0]] == 0:
                    tentative_g_score = g_score[current] + 1

                    if tentative_g_score < g_score.get(neighbor, float('inf')):
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g_score
                        f_score[neighbor] = tentative_g_score + manhattan_distance(neighbor, goal)
                        open_set.add(neighbor)

    return []  # no path found

def dijkstra(start, goal, grid):
    open_set = {start}
    came_from = {start: None}
    g_score = {start: 0}

    while open_set:
        current = min(open_set, key=lambda x: g_score.get(x, float('inf')))

        if current == goal:
            # reconstruct path
            path = []
            while current is not None:
                path.append(current)
                current = came_from[current]
            return path[::-1]  # return reversed path

        open_set.remove(current)

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # left, right, up, down
        directions = random.sample(directions, len(directions))  # shuffle directions to add randomness
        for dx, dy in directions:
            neighbor = (current[0] + dx, current[1] + dy)

            if 0 <= neighbor[0] < config.world_size[0] and 0 <= neighbor[1] < config.world_size[1]:
                if grid[neighbor[1]][neighbor[0]] == 0:
                    tentative_g_score = g_score[current] + 1

                    if tentative_g_score < g_score.get(neighbor, float('inf')):
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g_score
                        open_set.add(neighbor)

    return []  # no path found

class Pathfinder:
    types = {"BFS": bfs, "DFS": dfs, "A*": a_star, "Dijkstra": dijkstra}

    def __init__(self):
        self.type = "Dijkstra"

    def find_path(self, start, goal, grid):
        return Pathfinder.types[self.type](start, goal, grid)

    def set_algorithm(self, algorithm):
        self.type = algorithm

    @classmethod
    def get_available_algorithms(cls):
        return list(cls.types.keys())