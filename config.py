import pygame

res_x = 1280 * 3 / 4
res_y = 720 * 3 / 4
world_size = (35, 20)
grid_size = 25
screen_offset = (round(res_x / 2 - world_size[0] * grid_size / 2), round(res_y / 2 - world_size[1] * grid_size / 2))
UPDATE_WORLD = pygame.event.custom_type()

# grid to pixel conversion
def convert_gtp(grid_x, grid_y):
    pixel_x = grid_x * grid_size + screen_offset[0]
    pixel_y = grid_y * grid_size + screen_offset[1]
    return round(pixel_x), round(pixel_y)

# pixel to grid conversion
def convert_ptg(pixel_x, pixel_y) -> type[tuple[int, int]]:
    grid_x = (pixel_x - screen_offset[0]) // grid_size
    grid_y = (pixel_y - screen_offset[1]) // grid_size
    return round(grid_x), round(grid_y)