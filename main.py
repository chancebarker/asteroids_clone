import sys
import pygame
from shot import Shot
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player
from asteroids import Asteroids
from asteroidfield import AsteroidField
from logger import log_event

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    running = True
    
    black = (0, 0, 0)

    clock = pygame.time.Clock()

    dt = 0

    updatable = pygame.sprite.Group()

    drawable = pygame.sprite.Group()

    asteroids = pygame.sprite.Group()

    shots = pygame.sprite.Group()


    Player.containers = (updatable, drawable)

    Asteroids.containers = (updatable, drawable, asteroids)

    Shot.containers = (updatable, drawable, shots)

    AsteroidField.containers = (updatable)

    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    
    asteroid_field = AsteroidField()


    # Main game loop
    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # Fill the screen with black
        screen.fill(black)

        # This draws all objects in the drawable group. Draw the player before updating its position.
        for object in drawable:
            object.draw(screen)

        # Using the group updatable, this updates player, asteroids, bullets, etc. after drawing them. This way, the player will be drawn in its current position before moving to the next position.
        updatable.update(dt)

        # Check for collisions between shots and asteroids
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        # Check for collisions between the player and asteroids
        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()



        # Update the display to make the changes visible
        pygame.display.flip() # or pygame.display.update()
            
        dt = clock.tick(60) / 1000.0
        print(dt)

    

if __name__ == "__main__":
    main()
