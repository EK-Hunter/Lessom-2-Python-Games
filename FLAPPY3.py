import pygame
import random
import sys

pygame.init()

# Game Constants
WIDTH = 500
HEIGHT = 700
FPS = 60


PARCHMENT_BG = (245, 238, 220)   
INK_BLACK = (40, 40, 40)         
CERAMIC_BLUE = (70, 130, 180)    
MATCHA_GREEN = (95, 125, 88)     
SUN_RED = (180, 50, 50)          
WHITE = (255, 255, 255)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - Ukiyo-e Style")

clock = pygame.time.Clock()

font = pygame.font.SysFont(None, 40)
big_font = pygame.font.SysFont(None, 70)

# Bird properties
bird_x = 120
bird_y = HEIGHT // 2
bird_radius = 18

gravity = 0.5
velocity = 0
jump_strength = -9

# Pipe properties
pipe_width = 80
pipe_gap = 180
pipe_speed = 4

pipes = []

def create_pipe():
    # Dynamically scale pipe height based on window HEIGHT
    min_height = 50
    max_height = HEIGHT - pipe_gap - 50
    height = random.randint(min_height, max_height)
    
    return {
        "x": WIDTH,
        "top": height,
        "bottom": height + pipe_gap,
        "passed": False
    }

pipes.append(create_pipe())

score = 0
high_score = 0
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

    # 1. Events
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

    # 2. Game Logic
    if not game_over:
        # Bird physics
        velocity += gravity
        bird_y += velocity

        # Screen boundaries check
        if bird_y - bird_radius <= 0 or bird_y + bird_radius >= HEIGHT:
            game_over = True

        # Move pipes
        for pipe in pipes:
            pipe["x"] -= pipe_speed

        # Remove old pipes safely
        if len(pipes) > 0 and pipes[0]["x"] + pipe_width < 0:
            pipes.pop(0)

        # Add new pipes
        if pipes[-1]["x"] < WIDTH - 220:
            pipes.append(create_pipe())

        # Create bounding rect for bird collision
        bird_rect = pygame.Rect(
            bird_x - bird_radius,
            bird_y - bird_radius,
            bird_radius * 2,
            bird_radius * 2
        )

        # Pipe logic & Collision
        for pipe in pipes:
            if not pipe["passed"] and pipe["x"] + pipe_width < bird_x:
                pipe["passed"] = True
                score += 1

            top_rect = pygame.Rect(pipe["x"], 0, pipe_width, pipe["top"])
            bottom_rect = pygame.Rect(
                pipe["x"],
                pipe["bottom"],
                pipe_width,
                HEIGHT - pipe["bottom"]
            )

            if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                game_over = True

    # High score logic
    if game_over and score > high_score:
        high_score = score

    # 3. Drawing (Themed Background & Elements)
    screen.fill(PARCHMENT_BG)

    for pipe in pipes:
        # Pipe fill
        pygame.draw.rect(screen, MATCHA_GREEN, (pipe["x"], 0, pipe_width, pipe["top"]))
        pygame.draw.rect(screen, MATCHA_GREEN, (pipe["x"], pipe["bottom"], pipe_width, HEIGHT - pipe["bottom"]))
        
        # Ink outline for pipes (retro aesthetic)
        pygame.draw.rect(screen, INK_BLACK, (pipe["x"], 0, pipe_width, pipe["top"]), 3)
        pygame.draw.rect(screen, INK_BLACK, (pipe["x"], pipe["bottom"], pipe_width, HEIGHT - pipe["bottom"]), 3)

    # Bird (Crimson Sun style)
    pygame.draw.circle(screen, SUN_RED, (bird_x, int(bird_y)), bird_radius)
    pygame.draw.circle(screen, INK_BLACK, (bird_x, int(bird_y)), bird_radius, 3)

    # UI Rendering (Ink colored text)
    score_text = font.render(f"Score: {score}", True, INK_BLACK)
    high_score_text = font.render(f"High Score: {high_score}", True, INK_BLACK)
    screen.blit(score_text, (20, 20))
    screen.blit(high_score_text, (20, 60))

    if game_over:
        game_over_text = big_font.render("GAME OVER", True, SUN_RED)
        restart_text = font.render("Press 'R' to Restart", True, INK_BLACK)

        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 60))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 10))

    pygame.display.flip()