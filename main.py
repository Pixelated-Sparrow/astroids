import pygame
from constants import *
from logger import log_state
from player import *

def main():
    pygame.init()

    clock = pygame.time.Clock()
    dt = 0

    Player1 = Player(SCREEN_WIDTH / 2,SCREEN_HEIGHT / 2)

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = clock.tick(60) / 1000
        Player1.update(dt)

        screen.fill("black")
        Player1.draw(screen)
        pygame.display.flip()



if __name__ == "__main__":
    main()
