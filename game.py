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

    ui = UI(manager)

def handle_events(event):
    if ui.process_events(event, pathfinder):
        return

    goal.handle_click(event)
    tile_manager.handle_click(event, (goal.x, goal.y))
    if event.type == config.UPDATE_WORLD:
        character.update_path((goal.x, goal.y), tile_manager.grid)

def functionality(dt):
    character.move()
    
    ui.update(dt, pathfinder)

def render(screen):
    screen.fill("purple")

    tile_manager.draw(screen)
    goal.draw(screen)
    character.draw(screen)

    ui.draw_ui(screen)
