
import pygame
import random
import math

# ---------------------------------
# 1. INITIALIZE PYGAME
# ---------------------------------

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Airplane")

clock = pygame.time.Clock()

# ---------------------------------
# 2. LOAD GAME IMAGES
# ---------------------------------

background = pygame.image.load("bg_fit.png")
background = pygame.transform.scale(background, (800, 600))

plane_image = pygame.image.load("plane.svg").convert_alpha()
plane_image = pygame.transform.scale(plane_image, (96, 96))

enemy_image = pygame.image.load("enemy.svg").convert_alpha()
enemy_image = pygame.transform.scale(enemy_image, (96, 96))

# ---------------------------------
# 3. SET AIRPLANE POSITION
# ---------------------------------

plane_rect = plane_image.get_rect()

plane_rect.centerx = 400
plane_rect.bottom = 570

plane_speed = 5

# ---------------------------------
# 4. SET ENEMY POSITION
# ---------------------------------

enemy_rect = enemy_image.get_rect()

enemy_rect.centerx = 400
enemy_rect.top = 50

enemy_speed = 3

# ---------------------------------
# 5. CREATE BULLET CLASS
# ---------------------------------

class Bullet:

    def __init__(self, airplane):

        self.image = pygame.image.load("b.svg").convert_alpha()

        self.image = pygame.transform.scale(
            self.image, (41, 41)
        )

        self.rect = self.image.get_rect()

        self.rect.centerx = airplane.centerx
        self.rect.bottom = airplane.top

        self.speed = 7

    def move(self):

        self.rect.y -= self.speed

    def display(self):

        screen.blit(self.image, self.rect)

    def hit_enemy(self, enemy):

        # Bullet top-center point
        bullet_x = self.rect.centerx
        bullet_y = self.rect.top

        # Enemy bottom-center point
        enemy_x = enemy.centerx
        enemy_y = enemy.bottom

        distance_between = distance(
            bullet_x, bullet_y,
            enemy_x, enemy_y
        )

        if distance_between < 50:
            return True

        return False


# ---------------------------------
# 6. DISTANCE FUNCTION
# ---------------------------------

def distance(x1, y1, x2, y2):

    return math.sqrt(
        (x2 - x1) ** 2 +
        (y2 - y1) ** 2
    )


# ---------------------------------
# 7. CREATE BULLET LIST
# ---------------------------------

bullets = []


# ---------------------------------
# 8. CREATE SCORE
# ---------------------------------

score = 0

game_font = pygame.font.Font(None, 36)


def show_score():

    score_text = game_font.render(
        "Score: " + str(score),
        True,
        (255, 255, 255)
    )

    screen.blit(score_text, (10, 10))


# ---------------------------------
# 9. MAIN GAME LOOP
# ---------------------------------

running = True

while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Shoot when SPACE is pressed
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                new_bullet = Bullet(plane_rect)

                bullets.append(new_bullet)

    # ---------------------------------
    # 10. MOVE THE AIRPLANE
    # ---------------------------------

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        plane_rect.x -= plane_speed

    if keys[pygame.K_RIGHT]:
        plane_rect.x += plane_speed

    if keys[pygame.K_UP]:
        plane_rect.y -= plane_speed

    if keys[pygame.K_DOWN]:
        plane_rect.y += plane_speed

    # Keep airplane inside the window
    plane_rect.clamp_ip(screen.get_rect())

    # ---------------------------------
    # 11. MOVE THE ENEMY
    # ---------------------------------

    enemy_rect.x += enemy_speed

    if enemy_rect.right >= 800:

        enemy_rect.right = 800
        enemy_speed = -abs(enemy_speed)
        enemy_rect.y += 30

    if enemy_rect.left <= 0:

        enemy_rect.left = 0
        enemy_speed = abs(enemy_speed)
        enemy_rect.y += 30

    # Move enemy back to the top if necessary
    if enemy_rect.bottom > 600:

        enemy_rect.centerx = random.randint(48, 752)
        enemy_rect.top = 30

    # ---------------------------------
    # 12. MOVE AND CHECK BULLETS
    # ---------------------------------

    for bullet in bullets[:]:

        bullet.move()

        # Remove bullets that leave the screen
        if bullet.rect.bottom < 0:

            bullets.remove(bullet)
            continue

        # Check whether bullet hits enemy
        if bullet.hit_enemy(enemy_rect):

            print("Enemy Hit!")

            score += 1

            # Move enemy to a random position
            enemy_rect.centerx = random.randint(48, 752)
            enemy_rect.top = random.randint(30, 150)

            # Remove bullet after hit
            bullets.remove(bullet)

    # ---------------------------------
    # 13. DRAW EVERYTHING
    # ---------------------------------

    screen.blit(background, (0, 0))

    screen.blit(enemy_image, enemy_rect)

    screen.blit(plane_image, plane_rect)

    # Display all bullets
    for bullet in bullets:

        bullet.display()

    # Display score
    show_score()

    # Update the display
    pygame.display.flip()

    # Control game speed
    clock.tick(60)


# ---------------------------------
# 14. CLOSE THE GAME
# ---------------------------------

pygame.quit()

