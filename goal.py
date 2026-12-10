import pygame
import config

class Goal:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        self.color = (0, 255, 0)  # Green color for the goal
        self.update_world_event = pygame.event.Event(config.UPDATE_WORLD)

    def draw(self, screen):
        x, y = config.convert_gtp(self.x, self.y)
        rect = pygame.Rect(x + 2, y + 2, config.grid_size - 4, config.grid_size - 4)
        pygame.draw.rect(screen, self.color, rect)

    def handle_click(self, event):
        # check if clicked
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 3:
                x, y = config.convert_ptg(event.pos[0], event.pos[1])

                # check if click is within grid bounds
                if 0 <= x < config.world_size[0] and 0 <= y < config.world_size[1]:
                    self.x = x
                    self.y = y
                    pygame.event.post(self.update_world_event)
