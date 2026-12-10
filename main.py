# Example file showing a basic pygame "game loop"
import pygame
import game

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        game.handle_events(event)

    game.functionality()

    game.render(screen)

    clock.tick(60)  # limits FPS to 60

pygame.quit()