import pygame
import random

# --- Setup ---
pygame.init()
CELL = 25
COLS, ROWS = 24, 20
screen = pygame.display.set_mode((COLS * CELL, ROWS * CELL))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)


def new_food(snake):
    while True:
        pos = (random.randrange(COLS), random.randrange(ROWS))
        if pos not in snake:
            return pos


def reset():
    snake = [(12, 10), (11, 10), (10, 10)]
    return snake, (1, 0), new_food(snake), 0


snake, direction, food, score = reset()
game_over = False

# --- Game loop ---
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_over and event.key == pygame.K_SPACE:
                snake, direction, food, score = reset()
                game_over = False
            elif event.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)
            elif event.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

    if not game_over:
        # Move: add a new head in the current direction
        head = (snake[0][0] + direction[0], snake[0][1] + direction[1])

        # Hit a wall or itself? Game over
        if (head in snake or not 0 <= head[0] < COLS
                or not 0 <= head[1] < ROWS):
            game_over = True
        else:
            snake.insert(0, head)
            if head == food:
                score += 1
                food = new_food(snake)  # grow: keep the tail
            else:
                snake.pop()             # no food: drop the tail

    # --- Draw ---
    screen.fill((20, 24, 40))
    pygame.draw.rect(screen, (255, 80, 80),
                     (food[0] * CELL, food[1] * CELL, CELL, CELL),
                     border_radius=8)
    for i, (x, y) in enumerate(snake):
        color = (190, 240, 20) if i == 0 else (120, 200, 30)
        pygame.draw.rect(screen, color,
                         (x * CELL + 1, y * CELL + 1, CELL - 2, CELL - 2),
                         border_radius=6)
    screen.blit(font.render(f"Score: {score}", True, (255, 255, 255)),
                (10, 10))
    if game_over:
        msg = font.render("Game Over! Press SPACE", True, (255, 255, 255))
        screen.blit(msg, msg.get_rect(center=screen.get_rect().center))

    pygame.display.flip()
    clock.tick(10)

pygame.quit()
