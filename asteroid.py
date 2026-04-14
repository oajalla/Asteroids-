import pygame
from circleshape import CircleShape
from constants import *
from logger import *
import random

# class inherits from circle template


class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position,
                           self.radius, LINE_WIDTH)

    def update(self, dt: float):
        # Asteroids move in straight line
        self.position += self.velocity * dt

    def split(self):
        if self.radius <= ASTEROID_MIN_RADIUS:
            return self.kill()
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)
        first_split = self.velocity.rotate(random_angle)
        second_split = self.velocity.rotate(-random_angle)
        asteroid = Asteroid(self.position.x, self.position.y,
                            self.radius - ASTEROID_MIN_RADIUS)
        asteroid.velocity = first_split * 1.2

        asteroid = Asteroid(self.position.x, self.position.y,
                            self.radius - ASTEROID_MIN_RADIUS)
        asteroid.velocity = second_split * 1.2
        self.kill()
