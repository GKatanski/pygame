import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random 

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white",self.position , self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self) -> None:
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        random_angle = random.uniform(20.0,50.0)
        a = self.velocity.rotate(random_angle)
        b = self.velocity.rotate(-random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = a * 1.2
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = b * 1.2

        ## a bit more more readable solution:
         ##   new_asteroid1 = Asteroid(self.position[0], self.position[1], self.radius / 2)
         ##   new_asteroid2 = Asteroid(self.position[0], self.position[1], self.radius / 2)
         ##   new_asteroid1.velocity = pygame.math.Vector2.rotate(self.velocity, random_angle)*1.2
        ## new_asteroid2.velocity = pygame.math.Vector2.rotate(self.velocity, -random_angle)*1.2


            

    