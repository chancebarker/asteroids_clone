import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    pygame.init()
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    running = True
    
    black = (0, 0, 0)

    clock = pygame.time.Clock()

    dt = 0

    while running:
        log_state()
        for event in pygame.event.get():
            pass
        # Fill the screen with black
        screen.fill(black)

        # Update the display to make the changes visible
        pygame.display.flip() # or pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        clock.tick(60)
        dt = clock.tick() / 1000.0
        print(dt)

if __name__ == "__main__":
    main()
