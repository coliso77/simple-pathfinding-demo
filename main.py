# Example file showing a basic pygame "game loop"
import pygame
import pygame_gui
import game
import config

# pygame setup
pygame.init()
screen = pygame.display.set_mode((config.res_x, config.res_y))
manager = pygame_gui.UIManager((config.res_x, config.res_y), theme_path=config.UI_THEME)
clock = pygame.time.Clock()
running = True

game.init_game(manager)

while running:
    dt = clock.tick(60) / 1000.0

    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        game.handle_events(event)

    game.functionality(dt)

    game.render(screen)

    pygame.display.flip()

pygame.quit()