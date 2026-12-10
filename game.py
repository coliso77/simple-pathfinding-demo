from tilemanager import *
from character import *
from goal import *
import config

tile_manager = TileManager()
character = Character(0, 0)
goal = Goal(config.world_size[0] - 1, config.world_size[1] - 1)
character.bfs((goal.x, goal.y), tile_manager.grid)

def handle_events(event):
    goal.handle_click(event)
    tile_manager.handle_click(event, (goal.x, goal.y))
    if event.type == config.UPDATE_WORLD:
            character.bfs((goal.x, goal.y), tile_manager.grid)

def functionality():
    character.move()

def render(screen):
    screen.fill("purple")

    tile_manager.draw(screen)
    goal.draw(screen)
    character.draw(screen)

    pygame.display.flip()
