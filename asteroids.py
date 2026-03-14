import random

from logger import log_event
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
import pygame

class Asteroids(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        elif self.radius > ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            random.uniform(20, 50)
            self.velocity.rotate(180)
            # call the .rotate again for the second asteroid but with the opposite direction
            new_asteroid = self.velocity.rotate(-180)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroids(self.position.x, self.position.y, new_radius)
            asteroid2 = Asteroids(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = self.velocity * 1.2
            asteroid2.velocity = new_asteroid * 1.2