from tilemanager import *
from character import *
from goal import *

tile_manager = TileManager()
character = Character(3, 3)
goal = Goal(15, 12)

def handle_events(event):
    goal.handle_click(event)
    tile_manager.handle_click(event, (goal.x, goal.y))

def functionality():
    character.move(goal, tile_manager.grid)

def render(screen):
    screen.fill("purple")

    tile_manager.draw(screen)
    goal.draw(screen)
    character.draw(screen)

    pygame.display.flip()
