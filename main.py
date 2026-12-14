import pygame
import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
from player import Player
from constants import *
from logger import log_state, log_event
from shot import Shot
def main():
    pygame.init()
    clock = pygame.time.Clock()
    updatable: pygame.sprite.Group = pygame.sprite.Group()
    drawable: pygame.sprite.Group = pygame.sprite.Group()
    asteroids: pygame.sprite.Group = pygame.sprite.Group()
    shots: pygame.sprite.Group = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()
    Player.containers = (updatable, drawable)
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
     dt = clock.tick(60) / 1000
     log_state()
     for event in pygame.event.get():
         if event.type == pygame.QUIT:
           return
     updatable.update(dt)
     for asteroid in asteroids:
        for shot in shots:
           if asteroid.collides_with(shot):
            log_event("asteroid_shot")
            shot.kill()
            asteroid.split()
     for asteroid in asteroids:
        if asteroid.collides_with(player):
           log_event("player_hit")
           print("Game over!")
           sys.exit()
     screen.fill("black")
     for obj in drawable:
       obj.draw(screen)
     pygame.display.flip()
if __name__ == "__main__":
    main()

