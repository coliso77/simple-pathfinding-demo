import pygame_gui
from tilemanager import *
from character import *
from goal import *
import config
from pathfinder import Pathfinder
from ui import UI

def init_game(manager):
    global pathfinder, tile_manager, character, goal, ui
    pathfinder = Pathfinder()
    tile_manager = TileManager()
    character = Character(0, 0, pathfinder)
    goal = Goal(config.world_size[0] - 1, config.world_size[1] - 1)
    character.update_path((goal.x, goal.y), tile_manager.grid)

    options = Pathfinder.get_available_algorithms()
    ui = UI(manager, pygame_gui.elements.UIDropDownMenu(
        options_list=options,
        starting_option=options[0],
        relative_rect=pygame.Rect((10, 10), (200, 38)),
        manager=manager,
    ))

def handle_events(event):
    if ui.process_events(event, pathfinder):
        return

    goal.handle_click(event)
    tile_manager.handle_click(event, (goal.x, goal.y))
    if event.type == config.UPDATE_WORLD:
        character.update_path((goal.x, goal.y), tile_manager.grid)

def functionality(dt):
    character.move()
    
    ui.update(dt)

def render(screen):
    screen.fill("purple")

    tile_manager.draw(screen)
    goal.draw(screen)
    character.draw(screen)

    ui.draw_ui(screen)
