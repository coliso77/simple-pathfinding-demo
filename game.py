from tilemanager import *
from character import *
from goal import *

tile_manager = TileManager()
character = Character(0, 0)
goal = Goal(15, 12)

def handle_events(event):
    goal.handle_click(event)
    tile_manager.handle_click(event, (goal.x, goal.y))
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
            character.bfs((goal.x, goal.y), tile_manager.grid)

def functionality():
    character.move()

def render(screen):
    screen.fill("purple")

    tile_manager.draw(screen)
    goal.draw(screen)
    character.draw(screen)

    pygame.display.flip()
