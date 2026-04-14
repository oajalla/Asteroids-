import pygame
from constants import *
from asteroid import *
from asteroidfield import AsteroidField
from logger import log_state, log_event
from player import Player
from shot import Shot
import sys


def main():
    pygame.init()
    # Setting the screen size
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Player in containers on pygame
    Player.containers = (updatable, drawable)

    # Creating Player
    player_x = SCREEN_WIDTH / 2
    player_y = SCREEN_HEIGHT / 2
    player = Player(player_x, player_y)

    Asteroid.containers = (asteroids, updatable, drawable)

    # Asteroid field containers, it will be updated but not permanently drawed
    AsteroidField.containers = (updatable,)
    # Instantiating Asteroid field
    asteroidField = AsteroidField()

    # Shot containers
    Shot.containers = (shots, drawable, updatable)

    dt = 0

    while True:
        screen.fill("black")
        # Draws the player
        for item in drawable:
            item.draw(screen)
        # Draws the screen
        updatable.update(dt)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        log_state()
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                return sys.exit()
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        pygame.display.flip()
        dt_milliseconds = clock.tick(60)
        dt = dt_milliseconds / 1000


if __name__ == "__main__":
    main()
