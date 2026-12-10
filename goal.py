import pygame
import config

class Goal:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.color = (0, 255, 0)  # Green color for the goal

    def draw(self, screen):
        rect = pygame.Rect(self.x * config.grid_size + config.screen_offset[0] + 2, self.y * config.grid_size + config.screen_offset[1] + 2, config.grid_size - 4, config.grid_size - 4)
        pygame.draw.rect(screen, self.color, rect)

    def handle_click(self, event):
        # check if clicked
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:
                # get click in relation to grid
                x = event.pos[0] - config.screen_offset[0]
                y = event.pos[1] - config.screen_offset[1]

                # check if click is within grid bounds
                if 0 <= x < config.world_size[0] * config.grid_size and 0 <= y < config.world_size[1] * config.grid_size:
                    # get index of grid square clicked
                    x = x // config.grid_size
                    y = y // config.grid_size

                    self.x = x
                    self.y = y
