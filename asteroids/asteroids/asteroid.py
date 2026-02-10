import pygame
import random
from logger import log_event
from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__( self, x, y, radius):
        super().__init__(x, y, radius)

        pass

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
        pass

    def update(self, dt):
        self.position += (self.velocity * dt)

        pass
        
    def split(self):
        new_direction = random.uniform(20, 50)
        if self.radius <= ASTEROID_MIN_RADIUS:
            self.kill()
        else:
            log_event("asteroid_split")
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_roid_a = Asteroid(self.position.x, self.position.y, new_radius)
            new_roid_b = Asteroid(self.position.x, self.position.y, new_radius)
            new_roid_a.velocity = self.velocity.rotate(new_direction)      * 1.2
            new_roid_b.velocity = self.velocity.rotate(-1 * new_direction) * 1.2
            self.kill()
            