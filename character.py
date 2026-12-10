import pygame
import config
from collections import deque
import random
import math

class Character:
    def __init__(self, x: int, y: int, pathfinder):
        self.x, self.y = config.convert_gtp(x, y)
        self.pathfinder = pathfinder
        self.speed = 3  # pixels per frame
        self.color = (255, 0, 0)  # Red color for the character
        self.path = []  # Initialize path as an empty list

    def draw(self, screen):
        rect = pygame.Rect(self.x + 5, self.y + 5, 15, 15)
        pygame.draw.ellipse(screen, self.color, rect)

        # draw pathfinding path
        for i in self.path:
            x, y = config.convert_gtp(i[0], i[1])
            pygame.draw.ellipse(screen, (0, 0, 255), (x + 10, y + 10, 5, 5))

    def move(self):
        if len(self.path) >= 1:
            # get x, y of character in relation to grid
            x, y = config.convert_gtp(self.path[0][0], self.path[0][1])

            # get direction to move to the goal
            dx = x - self.x
            dy = y - self.y

            # move in the direction of the goal
            if abs(dx) >= self.speed:
                self.x += abs(dx)/dx *self.speed
            if abs(dy) >= self.speed:
                self.y += abs(dy)/dy *self.speed

            if math.dist((self.x, self.y), (config.convert_gtp(self.path[0][0], self.path[0][1]))) <= self.speed:
                self.path.pop(0)  # remove the first element if it's the current position

    def update_path(self, goal, grid):
        x, y = config.convert_ptg(self.x + config.grid_size / 2, self.y + config.grid_size / 2)
        self.path = self.pathfinder.find_path((x, y), goal, grid)


    # def bfs(self, goal, grid):
    #     # get x, y of character in relation to grid
    #     x, y = config.convert_ptg(self.x + config.grid_size / 2, self.y + config.grid_size / 2)

    #     queue = deque([(x, y)])
    #     path = {(x, y): None}

    #     while queue:
    #         current = queue.popleft()

    #         if current == goal:
    #             break

    #         directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # left, right, up, down
    #         directions = random.sample(directions, len(directions))  # shuffle directions to add randomness
    #         for dx, dy in directions:
    #             neighbor = (current[0] + dx, current[1] + dy)

    #             if 0 <= neighbor[0] < config.world_size[0] and 0 <= neighbor[1] < config.world_size[1]:
    #                 if grid[neighbor[1]][neighbor[0]] == 0 and neighbor not in path:
    #                     queue.append(neighbor)
    #                     path[neighbor] = current

    #     if goal not in path:
    #         self.path = [] # no path found
    #         return None

    #     # reconstruct path
    #     current = goal
    #     path_list = []
    #     while current is not None:
    #         path_list.append(current)
    #         current = path[current]
    #     self.path = path_list[::-1]  # return reversed path

