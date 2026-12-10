import pygame
import pygame_gui

class UI:
    def __init__(self, manager, select):
        self.manager = manager
        self.select = select

    def process_events(self, event, pathfinder):
        self.manager.process_events(event)

        if (event.type == pygame_gui.UI_DROP_DOWN_MENU_CHANGED):
            pathfinder.set_algorithm(event.text)

        was_expanded = self.select.current_state == self.select.menu_states["expanded"]
        if event.type == pygame.MOUSEBUTTONUP and was_expanded:
            return True

    def update(self, dt):
        self.manager.update(dt)

    def draw_ui(self, screen):
        self.manager.draw_ui(screen)