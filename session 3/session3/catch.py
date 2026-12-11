import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

PADDLE_COLOR = (70, 200, 255)
BALL_COLOR = (255, 190, 60)
TEXT_COLOR = (240, 240, 245)
GAMEOVER_COLOR = (255, 95, 95)

font_ui = pygame.font.SysFont(None, 36)
font_big = pygame.font.SysFont(None, 64)

paddle = pygame.Rect((WIDTH - 130) // 2, HEIGHT - 50, 130, 18)
paddle_speed = 9

ball_x = random.randint(36, WIDTH - 36)
ball_y = -16
ball_radius = 16
fall_speed = 4.5

score = 0
lives = 3
game_over = False

running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_r:
                score = 0
                lives = 3
                game_over = False
                paddle.x = (WIDTH - paddle.width) // 2
                ball_x = random.randint(36, WIDTH - 36)
                ball_y = -16

    # UPDATE
    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            paddle.x -= paddle_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            paddle.x += paddle_speed

        paddle.x = max(0, min(WIDTH - paddle.width, paddle.x))

        ball_y += fall_speed

        ball_rect = pygame.Rect(
            ball_x - ball_radius,
            ball_y - ball_radius,
            ball_radius * 2,
            ball_radius * 2,
        )
        if ball_rect.colliderect(paddle) and ball_y < paddle.bottom:
            score += 1
            ball_x = random.randint(ball_radius + 20, WIDTH - ball_radius - 20)
            ball_y = -ball_radius
        elif ball_y - ball_radius > HEIGHT:
            lives -= 1
            if lives <= 0:
                lives = 0
                game_over = True
            else:
                ball_x = random.randint(ball_radius + 20, WIDTH - ball_radius - 20)
                ball_y = -ball_radius

    # DRAW
    screen.fill((20, 20, 35))
    pygame.draw.rect(screen, PADDLE_COLOR, paddle)
    pygame.draw.circle(screen, BALL_COLOR, (int(ball_x), int(ball_y)), ball_radius)

    score_surf = font_ui.render(f"Score: {score}", True, TEXT_COLOR)
    lives_surf = font_ui.render(f"Lives: {lives}", True, TEXT_COLOR)
    screen.blit(score_surf, (20, 16))
    screen.blit(lives_surf, (WIDTH - lives_surf.get_width() - 20, 16))

    if game_over:
        over_surf = font_big.render("Game Over", True, GAMEOVER_COLOR)
        restart_surf = font_ui.render("Press R to Restart", True, TEXT_COLOR)
        screen.blit(
            over_surf,
            ((WIDTH - over_surf.get_width()) // 2, HEIGHT // 2 - 50),
        )
        screen.blit(
            restart_surf,
            ((WIDTH - restart_surf.get_width()) // 2, HEIGHT // 2 + 15),
        )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()