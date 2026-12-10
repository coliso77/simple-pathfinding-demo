import pygame
import config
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