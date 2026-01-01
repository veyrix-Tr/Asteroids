import sys
import pygame
from asteroid import Asteroid
import asteroid
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from shot import Shot

VERSION = pygame.version.vernum

def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        for sprite in drawable:
            sprite.draw(screen)
        updatable.update(dt)
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit_asteroid")
                print("Game Over")
                sys.exit()
        
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("shot_hit_asteroid")
                    new_asteroids = asteroid.split() or []
                    for new_asteroid in new_asteroids:
                        new_asteroid.add(asteroid.groups())
                    asteroid.kill()
                    shot.kill()
                    break

        pygame.display.flip()
        dt = clock.tick(60) / 1000

# This line ensures that the main function is called only when this file is run directly; it won't run if it's imported as a module.
if __name__ == "__main__":
    main()
