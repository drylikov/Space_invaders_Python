import pygame
from pygame.sprite import Group
from ship import Ship
import control


def run():
    pygame.init()
    screen = pygame.display.set_mode((700, 800))
    pygame.display.set_caption("Space Invaders")
    bg_color = (14, 21, 37)
    ship = Ship(screen)
    bullets = Group()
    aliens = Group()
    control.generate_aliens(screen, aliens)

    while True:
        control.events(screen, ship, bullets)
        ship.ship_position()
        control.screen_update(bg_color, screen, ship, aliens, bullets)
        control.bullets_manage(bullets)
        control.update_aliens(aliens)


if __name__ == "__main__":
    run()
