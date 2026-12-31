import sys
import pygame
from bullet import Bullet
from alien import Alien


def events(screen, ship, bullets):
    # Handling game events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_d:
                ship.mright = True
            elif event.key == pygame.K_a:
                ship.mleft = True
            elif event.key == pygame.K_SPACE:
                new_bullet = Bullet(screen, ship)
                bullets.add(new_bullet)
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_d:
                ship.mright = False
            elif event.key == pygame.K_a:
                ship.mleft = False


def screen_update(bg_color, screen, ship, aliens, bullets):
    screen.fill(bg_color)
    for bullet in bullets.sprites():
        bullet.bullet_render()
    ship.render()
    aliens.draw(screen)
    pygame.display.flip()


def bullets_manage(bullets):
    # Delete old bullets and update active bullets
    bullets.update()
    for bullet in bullets.copy():
        if bullet.rect.bottom <= 0:
            bullets.remove(bullet)


def update_aliens(aliens):
    # Update aliens' position
    aliens.update()


def generate_aliens(screen, aliens):
    # Generate alien fleet
    alien = Alien(screen)
    alien_width = alien.rect.width
    number_alien_x = int((700 - 2 * alien_width) / alien_width)
    alien_height = alien.rect.height
    number_alien_y = int((800 - 100 - 2 * alien_height) / alien_height)

    for row_number in range(number_alien_y - 1):
        for alien_number in range(number_alien_x):
            alien = Alien(screen)
            alien.x = alien_width + (alien_width * alien_number)
            alien.y = alien_height + (alien_height * row_number)
            alien.rect.x = alien.x
            alien.rect.y = alien.y
            aliens.add(alien)
