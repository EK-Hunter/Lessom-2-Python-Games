import pygame
import random
import sys

pygame.init()


WIDTH = 500
HEIGHT = 700

FPS = 60

WHITE = (255, 255, 255)
BLUE = (135, 206, 235)
GREEN = (0, 180, 0)
YELLOW = (255, 220, 0)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)


bird_x = 120
bird_y = HEIGHT // 2
bird_radius = 18

gravity = 0.5
velocity = 0
jump_strength = -9


pipe_width = 80
pipe_gap = 180
pipe_speed = 4

pipes = []

def create_pipe():
    height = random.randint(100, 450)
    return {
        "x": WIDTH,
        "top": height,
        "bottom": height + pipe_gap,
        "passed": False
    }
pipes.append(create_pipe())

score = 0
game_over = False


def reset_game():
    global bird_y, velocity, pipes, score, game_over

    bird_y = HEIGHT // 2
    velocity = 0
    pipes = [create_pipe()]
    score = 0
    game_over = False


running = True

while running:

    clock.tick(FPS)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if not game_over:
                if event.key == pygame.K_SPACE:
                    velocity = jump_strength

            else:
                if event.key == pygame.K_r:
                    reset_game()

    if not game_over:

        # Bird physics
        velocity += gravity
        bird_y += velocity

        # Move pipes
        for pipe in pipes:
            pipe["x"] -= pipe_speed

        # Remove old pipes
        if pipes[0]["x"] + pipe_width < 0:
            pipes.pop(0)

        # Add new pipes
        if pipes[-1]["x"] < WIDTH - 220:
            pipes.append(create_pipe())

        # Score
        for pipe in pipes:
            if not pipe["passed"] and pipe["x"] + pipe_width < bird_x:
            pipe["passed"] = True
            score += 1

        # Collision
        bottom_rect = pygame.Rect(
            pipe["x"],
            pipe["bottom"],
            pipe_width,
            HEIGHT - pipe["bottom"]
        )

        if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
            game_over = True

# ----------------- DRAWING -----------------
screen.fill(BLUE)

for pipe in pipes:
    pygame.draw.rect(screen, GREEN, (pipe["x"], 0, pipe_width, pipe["top"]))
    pygame.draw.rect(screen, GREEN, (pipe["x"], pipe["bottom"], pipe_width, HEIGHT - pipe["bottom"]))

pygame.draw.circle(screen, YELLOW, (bird_x, int(bird_y)), bird_radius)
pygame.draw.circle(screen, BLACK, (bird_x, int(bird_y)), bird_radius, 2)

score_text = font.render(f"Score: {score}", True, WHITE)
screen.blit(score_text, (20, 20))

if game_over:
    if score > high_score:
        high_score = score
        
    game_over_text = big_font.render("GAME OVER", True, WHITE)
    restart_text = font.render("Press 'R' to Restart", True, WHITE)
    
    screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 60))
    screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 10))

pygame.display.flip()


