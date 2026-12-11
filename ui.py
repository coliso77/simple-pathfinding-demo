import pygame
import pygame_gui
from pygame_gui.core import ObjectID
from pathfinder import Pathfinder

class UI:
    def __init__(self, manager):
        self.manager = manager

        options = Pathfinder.get_available_algorithms()
        self.select = pygame_gui.elements.UIDropDownMenu(
            options_list=options,
            starting_option=options[0],
            relative_rect=pygame.Rect((10, 10), (200, 40)),
            manager=manager,
        )

        self.algo_info = {
            "BFS": "<b>Breadth-First Search</b><br>Checks every single square going around in a circle until the shortest path is found.",
            "DFS": "<b>Depth-First Search</b><br>Follows one path all the way through before trying again until finding the route.",
            "A*": "<b>A*</b><br>Ranks tiles by distance from the target to make checks in the direction of the target.",
        }

        r = self.select.relative_rect
        badge = 20
        self.info_btn = pygame_gui.elements.UIButton(
            relative_rect=pygame.Rect((r.right + 8, r.y + (r.height - badge) // 2), (badge, badge)),
            text="i",
            manager=manager,
            object_id=ObjectID(object_id="#info_badge"),
        )

        self.popup = pygame_gui.elements.UITextBox(
            html_text=self.algo_info[options[0]],
            relative_rect=pygame.Rect((r.right + badge + 16, r.y), (240, 117)),
            manager=manager,
            visible=0,
            object_id=ObjectID(object_id="#info_popup"),
        )
        self.popup.change_layer(10)

    def process_events(self, event, pathfinder):
        self.manager.process_events(event)

        # to catch for when not a ui element
        try:
            me = event.ui_element
        except AttributeError:
            return None

        if me == self.select:
            if (event.type == pygame_gui.UI_DROP_DOWN_MENU_CHANGED):
                pathfinder.set_algorithm(event.text)

            was_expanded = self.select.current_state == self.select.menu_states["expanded"]
            if event.type == pygame.MOUSEBUTTONUP and was_expanded:
                return True

    def update(self, dt, pathfinder):
        if self.info_btn.hovered:
            self.popup.show()
            self.popup.set_text(self.algo_info[pathfinder.type])
        else:
            self.popup.hide()

        self.manager.update(dt)

    def draw_ui(self, screen):
        self.manager.draw_ui(screen)