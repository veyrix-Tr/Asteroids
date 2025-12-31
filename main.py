import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

VERSION = pygame.version.vernum

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        pygame.display.flip()

# This line ensures that the main function is called only when this file is run directly; it won't run if it's imported as a module.
if __name__ == "__main__":
    main()
