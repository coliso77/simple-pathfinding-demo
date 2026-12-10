import pygame

class TileManager:
    def __init__(self, size_x: int, size_y: int):
        self.size_x = size_x
        self.size_y = size_y
        self.center = (0, 0)
        self.grid = [[0 for _ in range(size_x)] for _ in range(size_y)]

    def change_grid(self, x: int, y: int):
        self.grid[y][x] = 1 - self.grid[y][x]

    def draw(self, screen):
        # get main grid
        rect = pygame.Rect(0, 0, self.size_x*25, self.size_y*25)
        rect.center = screen.get_rect().center

        # get coords of top left corner of grid
        self.center = (rect.x, rect.y)

        # draw main grid background
        pygame.draw.rect(screen, "grey", rect)

        # draw grid squares
        for y, y_value in enumerate(self.grid):
            for x, x_value in enumerate(y_value):
                if x_value == 1:
                    pygame.draw.rect(screen, "black", (rect.x + x*25, rect.y + y*25, 24, 24))
                else:
                    pygame.draw.rect(screen, "white", (rect.x + x*25, rect.y + y*25, 24, 24))

    def handle_click(self, event):
        # check if clicked
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                # get click in relation to grid
                x = event.pos[0] - self.center[0]
                y = event.pos[1] - self.center[1]

                # check if click is within grid bounds
                if 0 <= x < self.size_x * 25 and 0 <= y < self.size_y * 25:
                    # get index of grid square clicked
                    x = x // 25
                    y = y // 25
                    self.change_grid(x, y)

