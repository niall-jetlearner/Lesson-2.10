import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bumble Bee")

SKY_BLUE = (135, 206, 235)
YELLOW = (255, 215, 0)
BLACK = (0, 0, 0)
PINK = (255, 105, 180)
GREEN = (34, 139, 34)
WHITE = (255, 255, 255)

font = pygame.font.SysFont(None, 40)
large_font = pygame.font.SysFont(None, 72)

clock = pygame.time.Clock()
FPS = 60

GAME_TIME = 60  

bee_size = 40
bee_x = WIDTH // 2
bee_y = HEIGHT // 2
bee_speed = 5

flower_size = 25

def create_flower():
    return {
        "x": random.randint(20, WIDTH - 20),
        "y": random.randint(20, HEIGHT - 20)
    }

flower = create_flower()

score = 0
start_time = pygame.time.get_ticks()

running = True
game_over = False

while running:
    clock.tick(FPS)

    # Time remaining
    elapsed = (pygame.time.get_ticks() - start_time) / 1000
    time_left = max(0, int(GAME_TIME - elapsed))

    if time_left <= 0:
        game_over = True

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            bee_x -= bee_speed
        if keys[pygame.K_RIGHT]:
            bee_x += bee_speed
        if keys[pygame.K_UP]:
            bee_y -= bee_speed
        if keys[pygame.K_DOWN]:
            bee_y += bee_speed

        bee_x = max(0, min(WIDTH - bee_size, bee_x))
        bee_y = max(0, min(HEIGHT - bee_size, bee_y))

        bee_rect = pygame.Rect(bee_x, bee_y, bee_size, bee_size)
        flower_rect = pygame.Rect(
            flower["x"] - flower_size,
            flower["y"] - flower_size,
            flower_size * 2,
            flower_size * 2
        )

        if bee_rect.colliderect(flower_rect):
            score += 1
            flower = create_flower()

    screen.fill(SKY_BLUE)

    if not game_over:
        pygame.draw.circle(
            screen,
            PINK,
            (flower["x"], flower["y"]),
            flower_size
        )

        pygame.draw.circle(
            screen,
            GREEN,
            (flower["x"], flower["y"]),
            flower_size // 3
        )

        pygame.draw.ellipse(
            screen,
            YELLOW,
            (bee_x, bee_y, bee_size, bee_size)
        )

        pygame.draw.line(
            screen,
            BLACK,
            (bee_x + 12, bee_y),
            (bee_x + 12, bee_y + bee_size),
            3
        )
        pygame.draw.line(
            screen,
            BLACK,
            (bee_x + 28, bee_y),
            (bee_x + 28, bee_y + bee_size),
            3
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (bee_x + 10, bee_y + 8),
            10
        )
        pygame.draw.circle(
            screen,
            WHITE,
            (bee_x + 30, bee_y + 8),
            10
        )

        score_text = font.render(f"Score: {score}", True, BLACK)
        timer_text = font.render(f"Time: {time_left}", True, BLACK)

        screen.blit(score_text, (10, 10))
        screen.blit(timer_text, (WIDTH - 140, 10))

    else:
        game_over_text = large_font.render("Game Over!", True, BLACK)
        final_score_text = font.render(
            f"Final Score: {score}",
            True,
            BLACK
        )

        screen.blit(
            game_over_text,
            (
                WIDTH // 2 - game_over_text.get_width() // 2,
                HEIGHT // 2 - 60
            )
        )

        screen.blit(
            final_score_text,
            (
                WIDTH // 2 - final_score_text.get_width() // 2,
                HEIGHT // 2 + 20
            )
        )

    pygame.display.flip()

pygame.quit()