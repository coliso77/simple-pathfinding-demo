import pygame
import config

class Character:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.color = (255, 0, 0)  # Red color for the character

    def draw(self, screen):
        pygame.draw.ellipse(screen, self.color, (self.x + config.screen_offset[0], self.y + config.screen_offset[1], 15, 15))