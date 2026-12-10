from tilemanager import *

tile_manager = TileManager(35, 20)

def handle_events(event):
    tile_manager.handle_click(event)

def render(screen):
    screen.fill("purple")

    tile_manager.draw(screen)

    pygame.display.flip()
