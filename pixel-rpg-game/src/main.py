import pygame
from game.world import World
from game.player import Player

pygame.init()

screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Pixel RPG Game")

clock = pygame.time.Clock()
running = True

world = World()
player = Player(position=(screen_width//2, screen_height//2))

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Update game state
    world.update()
    player.update()

    # Render the game
    world.render(screen)
    player.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()