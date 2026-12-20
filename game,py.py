
import pygame
import random
import sys

pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Snake settings
block = 10
snake = [(100, 100), (90, 100), (80, 100)]
direction = "RIGHT"

# Food
food = (
    random.randrange(0, WIDTH, block),
    random.randrange(0, HEIGHT, block)
)

score = 0
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)

game_over = False

# Main game loop
while not game_over:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"

            elif event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"

            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"

            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

    # Move snake
    x, y = snake[0]

    if direction == "UP":
        y -= block
    elif direction == "DOWN":
        y += block
    elif direction == "LEFT":
        x -= block
    elif direction == "RIGHT":
        x += block

    new_head = (x, y)

    # Check wall collision
    if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
        game_over = True
        continue

    # Check self collision
    if new_head in snake[:-1]:
        game_over = True
        continue

    snake.insert(0, new_head)

    # Eat food
    if new_head == food:
        score += 1
        food = (
            random.randrange(0, WIDTH, block),
            random.randrange(0, HEIGHT, block)
        )
    else:
        snake.pop()

    # Draw screen
    screen.fill(BLACK)

    # Draw snake
    for part in snake:
        pygame.draw.rect(
            screen, GREEN,
            (part[0], part[1], block, block)
        )

    # Draw food
    pygame.draw.rect(
        screen, RED,
        (food[0], food[1], block, block)
    )

    # Show score
    score_text = font.render(
        "Score: " + str(score), True, WHITE
    )
    screen.blit(score_text, (10, 10))

    pygame.display.update()
    clock.tick(12)

# Game over screen
screen.fill(BLACK)

text = font.render("GAME OVER!", True, RED)
final_score = font.render(
    "Your Score: " + str(score), True, WHITE
)

screen.blit(text, (230, 150))
screen.blit(final_score, (220, 190))

pygame.display.update()
pygame.time.wait(3000)

pygame.quit()
sys.exit()
