from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
from logger import log_event
import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position = self.position + (self.velocity * dt)

    def split(self):
        self.kill()

        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 30)
            vectorA = self.velocity.rotate(angle)
            vectorB = self.velocity.rotate(-angle)
            NewRadius = self.radius - ASTEROID_MIN_RADIUS
            
            AsteroidA = Asteroid(self.position.x, self.position.y, NewRadius)
            AsteroidA.velocity = vectorA * 1.2
            
            AsteroidB = Asteroid(self.position.x, self.position.y, NewRadius)
            AsteroidB.velocity = vectorB * 1.2

