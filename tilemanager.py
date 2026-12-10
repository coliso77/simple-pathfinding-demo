import pygame
import config

class TileManager:
    def __init__(self):
        self.grid = [[0 for _ in range(config.world_size[0])] for _ in range(config.world_size[1])]

    def change_grid(self, x: int, y: int):
        self.grid[y][x] = 1 - self.grid[y][x]

    def draw(self, screen):
        # get main grid
        rect = pygame.Rect(0, 0, config.world_size[0]*config.grid_size, config.world_size[1]*config.grid_size)
        rect.center = screen.get_rect().center

        # get coords of top left corner of grid
        config.screen_offset = (rect.x, rect.y)

        # draw main grid background
        pygame.draw.rect(screen, "lightgrey", rect)

        # draw grid squares
        for y, y_value in enumerate(self.grid):
            for x, x_value in enumerate(y_value):
                rect = pygame.Rect(config.screen_offset[0] + x*config.grid_size + 1, config.screen_offset[1] + y*config.grid_size + 1, config.grid_size - 2, config.grid_size - 2)
                if x_value == 1:
                    pygame.draw.rect(screen, "black", rect)
                else:
                    pygame.draw.rect(screen, "white", rect)

    def handle_click(self, event, goal):
        # check if clicked
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 or event.button == 3:
                # get click in relation to grid
                x = event.pos[0] - config.screen_offset[0]
                y = event.pos[1] - config.screen_offset[1]

                # check if click is within grid bounds
                if 0 <= x < config.world_size[0] * config.grid_size and 0 <= y < config.world_size[1] * config.grid_size:
                    # get index of grid square clicked
                    x = x // config.grid_size
                    y = y // config.grid_size
                    # check if click is not on goal
                    if not x == goal[0] or not y == goal[1]:
                        if event.button == 1:
                            self.change_grid(x, y)
                    elif event.button == 3:
                        self.grid[y][x] = 0

