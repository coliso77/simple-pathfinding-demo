import pygame
import config

class Character:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.color = (255, 0, 0)  # Red color for the character

    def draw(self, screen):
        pygame.draw.ellipse(screen, self.color, (self.x + config.screen_offset[0], self.y + config.screen_offset[1], 15, 15))

    def move(self, goal, grid):
        # get x, y of character in relation to grid
        x, y = self.x // config.grid_size, self.y // config.grid_size

        # get direction to move to the goal
        dx = goal.x - x
        dy = goal.y - y

        # move in the direction of the goal
        if dx != 0:
            self.x += 1 if dx > 0 else -1
        if dy != 0:
            self.y += 1 if dy > 0 else -1
