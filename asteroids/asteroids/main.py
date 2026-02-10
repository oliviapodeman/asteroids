import pygame
import sys
from asteroidfield import AsteroidField
from asteroid import Asteroid
from constants import SCREEN_HEIGHT
from constants import SCREEN_WIDTH
from logger import log_state
from logger import log_event
from player import Player
from shot import Shot

def main():
    pygame.init()
    # creates the drawable and updatable sprite groups to make it easier to draw and update everything and also being able to exculed unneeded things 
    updatable = pygame.sprite.Group()
    drawable  = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots     = pygame.sprite.Group()
    Player.containers        = ( drawable, updatable )
    Asteroid.containers      = ( drawable, updatable, asteroids )
    AsteroidField.containers = ( updatable )
    Shot.containers          = ( shots, drawable, updatable )
    # creates character with initial starting position in the center of the screen
    character = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    # we also need to create the astroid field 
    field = AsteroidField()
    game_clock = pygame.time.Clock()
    fps_cap = 60
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    loop_state = 1


########################################################################  game loop start    
    while loop_state == 1:
        dt = (game_clock.tick(fps_cap) / 1000)
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            pass
# update block
#        character.update(dt)
        for thing in updatable:
            thing.update(dt)
# draw block
        screen.fill("black")
# player collision detection
        for roid in asteroids:
            if roid.collides_with(character) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            pass
# shot collision detection
        for roid in asteroids:
            for pew in shots:
                if roid.collides_with(pew):
                    log_event("asteroid_shot")
                    roid.split()
                    pew.kill()

        for thing in drawable:
            thing.draw(screen)
        
        pygame.display.flip()

########################################################################  game loop end


    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
