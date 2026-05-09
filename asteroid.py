import pygame
import random
from constants import *
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def move(self, dt):
        self.position += self.velocity * dt

    def split(self, dt):
        pygame.sprite.Sprite.kill(self)
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        
        new_velocity_1 = pygame.math.Vector2.rotate(self.velocity, split_angle) * 1.2
        new_velocity_2 = pygame.math.Vector2.rotate(self.velocity, -split_angle) * 1.2
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
        asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)

        asteroid1.velocity = new_velocity_1
        asteroid2.velocity = new_velocity_2

    def update(self, dt):
        self.move(dt)