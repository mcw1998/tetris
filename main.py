import pygame
from tileshape import *
from constants import *

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    tiles = pygame.sprite.Group()

    TileShape.containers = (updatable, drawable, tiles)

    someTile = TileShape("seven")


    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        for obj in updatable:
            obj.update(dt)

        screen.fill('black')
        for obj in drawable:
            obj.draw(screen)

        dt = clock.tick(60) / 1000
        pygame.display.flip()

    print("Hello from rpg-game!")


if __name__ == "__main__":
    main()
