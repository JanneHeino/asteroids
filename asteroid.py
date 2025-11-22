from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS, ASTEROID_MAX_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            print('self.radius <= asteroid_min_radius')
            return
        else:
            print('split else')
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            # asteroid_velocity1 = pygame.Vector2(0,1).rotate(angle)
            # asteroid_velocity2 = pygame.Vector2(0,1).rotate(-angle)
            asteroid_velocity1 = self.velocity.rotate(angle)
            asteroid_velocity2 = self.velocity.rotate(-angle)

            radius = self.radius - ASTEROID_MIN_RADIUS

            new_smaller_asteroid1 = Asteroid(self.position.x, self.position.y, radius)
            new_smaller_asteroid2 = Asteroid(self.position.x, self.position.y, radius)
            new_smaller_asteroid1.velocity = asteroid_velocity1 * 1.2
            new_smaller_asteroid2.velocity = asteroid_velocity2 * 1.2

            