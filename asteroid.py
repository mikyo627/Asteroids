from operator import ne
import pygame
from constants import LINE_WIDTH
from circleshape import CircleShape
import random
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
 

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y, radius)
        
    

    def draw(self, screen):
        pygame.draw.circle(screen,"white", self.position, self.radius, LINE_WIDTH)


    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        baby = Asteroid(self.position.x, self.position.y, new_radius)
        baby1 = Asteroid(self.position.x, self.position.y, new_radius)
        angle = random.uniform(20, 50)
        new_direction = self.velocity.rotate(angle)
        new_direction1 = self.velocity.rotate(-angle)
        baby.velocity = new_direction * 1.2
        baby1.velocity = new_direction1 * 1.2
