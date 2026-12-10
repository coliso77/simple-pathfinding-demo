import pygame
import config
import random

class TileManager:
    def __init__(self):
        self.grid = [[random.choices([0, 1], weights=[75, 25], k=1)[0] for _ in range(config.world_size[0])] for _ in range(config.world_size[1])]
        self.grid[0][0] = 0  # ensure starting position is walkable
        self.grid[config.world_size[1]-1][config.world_size[0]-1] = 0  # ensure goal position is walkable
        self.update_world_event = pygame.event.Event(config.UPDATE_WORLD)

    def change_grid(self, x: int, y: int):
        self.grid[y][x] = 1 - self.grid[y][x]

    def draw(self, screen):
        # get main grid
        rect = pygame.Rect(config.screen_offset[0], config.screen_offset[1], config.world_size[0]*config.grid_size, config.world_size[1]*config.grid_size)
        # rect.center = screen.get_rect().center

        # draw main grid background
        pygame.draw.rect(screen, "lightgrey", rect)

        # draw grid squares
        for y, y_value in enumerate(self.grid):
            for x, x_value in enumerate(y_value):
                _x, _y = config.convert_gtp(x, y)
                rect = pygame.Rect(_x + 1, _y + 1, config.grid_size - 2, config.grid_size - 2)
                if x_value == 1:
                    pygame.draw.rect(screen, "black", rect)
                else:
                    pygame.draw.rect(screen, "white", rect)

    def handle_click(self, event, goal):
        # check if clicked
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 or event.button == 3:
                x, y = config.convert_ptg(event.pos[0], event.pos[1])

                # check if click is within grid bounds
                if 0 <= x < config.world_size[0] and 0 <= y < config.world_size[1]:
                    # check if click is not on goal
                    if not x == goal[0] or not y == goal[1]:
                        if event.button == 1:
                            self.change_grid(x, y)
                    elif event.button == 3:
                        self.grid[y][x] = 0
                    pygame.event.post(self.update_world_event)

