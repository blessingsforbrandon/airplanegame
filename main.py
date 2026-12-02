
import pygame
import cairosvg
import io

# 1. Initialize Pygame
pygame.init()

# 2. Create the game window
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Airplane")

# Set game speed
clock = pygame.time.Clock()

# Function to load SVG images
def load_svg(filename, size):
    png_data = cairosvg.svg2png(url=filename)
    image = pygame.image.load(io.BytesIO(png_data))
    image = pygame.transform.scale(image, size)
    return image.convert_alpha()

# 3. Load background image
background = pygame.image.load("bg_fit.png")
background = pygame.transform.scale(
    background, (WIDTH, HEIGHT)
)

# 4. Load airplane image
plane = load_svg("plane.svg", (80, 80))

# 5. Load enemy image
enemy = load_svg("enemy.svg", (70, 70))

# Set starting positions
plane_x = (WIDTH - 80) // 2
plane_y = HEIGHT - 120

enemy_x = (WIDTH - 70) // 2
enemy_y = 40

# Set airplane movement speed
speed = 5

# 6. Main game loop
running = True

while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # 7 and 8. Check keyboard movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        plane_x -= speed

    if keys[pygame.K_RIGHT]:
        plane_x += speed

    if keys[pygame.K_UP]:
        plane_y -= speed

    if keys[pygame.K_DOWN]:
        plane_y += speed

    # 9. Keep airplane inside the window
    plane_x = max(0, min(plane_x, WIDTH - 80))
    plane_y = max(0, min(plane_y, HEIGHT - 80))

    # 10. Draw everything
    screen.blit(background, (0, 0))

    screen.blit(enemy, (enemy_x, enemy_y))

    screen.blit(plane, (plane_x, plane_y))

    # Update display
    pygame.display.flip()

    # Control frame rate
    clock.tick(60)

# Close Pygame
pygame.quit()
