import pygame

# --- Setup ---
pygame.init()
W, H = 640, 480
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Breakout")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
COLORS = [(255, 70, 120), (255, 160, 50), (255, 230, 60),
          (80, 230, 120), (70, 190, 255)]


def new_game():
    paddle = pygame.Rect(W // 2 - 50, H - 30, 100, 12)
    ball = pygame.Rect(W // 2 - 7, H // 2, 14, 14)
    bricks = [pygame.Rect(12 + col * 62, 50 + row * 24, 56, 18)
              for row in range(5) for col in range(10)]
    return paddle, ball, [4, -4], bricks, 3, 0


paddle, ball, speed, bricks, lives, score = new_game()

# --- Game loop ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if lives == 0 or not bricks:
                paddle, ball, speed, bricks, lives, score = new_game()

    if lives > 0 and bricks:
        # Paddle follows the arrow keys
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and paddle.left > 0:
            paddle.x -= 8
        if keys[pygame.K_RIGHT] and paddle.right < W:
            paddle.x += 8

        # Move the ball and bounce off the walls
        ball.x += speed[0]
        ball.y += speed[1]
        if ball.left <= 0 or ball.right >= W:
            speed[0] = -speed[0]
        if ball.top <= 0:
            speed[1] = -speed[1]

        # Bounce off the paddle (aim with where it lands)
        if ball.colliderect(paddle) and speed[1] > 0:
            speed[1] = -speed[1]
            speed[0] = (ball.centerx - paddle.centerx) // 8 or 1

        # Break a brick
        hit = ball.collidelist(bricks)
        if hit != -1:
            bricks.pop(hit)
            speed[1] = -speed[1]
            score += 10

        # Missed the ball? Lose a life
        if ball.top > H:
            lives -= 1
            ball.center = (W // 2, H // 2)
            speed = [4, -4]

    # --- Draw ---
    screen.fill((15, 10, 30))
    for brick in bricks:
        pygame.draw.rect(screen, COLORS[(brick.y - 50) // 24], brick,
                         border_radius=4)
    pygame.draw.rect(screen, (240, 240, 255), paddle, border_radius=6)
    pygame.draw.ellipse(screen, (255, 255, 255), ball)
    screen.blit(font.render(f"Score: {score}   Lives: {lives}", True,
                            (255, 255, 255)), (10, 10))
    if lives == 0 or not bricks:
        msg = "YOU WIN!" if not bricks else "GAME OVER"
        text = font.render(msg + "  Press SPACE", True, (255, 255, 255))
        screen.blit(text, text.get_rect(center=(W // 2, H // 2)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
