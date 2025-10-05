import pygame
from constants import *

# Base class for game objects
class TileShape(pygame.sprite.Sprite):
    def __init__(self, number, is_falling=True):
        # we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(SCREEN_WIDTH / 2, 0)
        self.velocity = pygame.Vector2(0, 10)
        self.grid = NUM_GRIDS[number]
        self.colour = NUM_COLOURS[number]
        self.is_falling = is_falling
        #self.radius = radius

    def draw(self, screen):
        #transposed = [list(col) for col in zip(*self.grid)]
        for i, col in enumerate(self.grid):
            for j, row in enumerate(col):
                if self.grid[i][j] == 1:
                            rect = pygame.Rect(
                                            int(self.position.x + (j - 2) * TILE_SIZE), 
                                            int(self.position.y + i * TILE_SIZE),
                                            TILE_SIZE, TILE_SIZE)
                            pygame.draw.rect(screen, self.colour, rect)
        
    def update(self, dt):
        if (self.is_falling):
            self.position += (self.velocity * dt)

        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate("R")
        if keys[pygame.K_d]:
            self.rotate("L")
        
    def rotate(self, dir):
        s = len(self.grid)
        if dir == "R":
            self.grid = [list(col) for col in zip(*self.grid[::-1])]
        else:
            self.grid = [list(col) for col in zip(*self.grid)][::-1]
