import random
import sys
import pygame

pygame.init()

WIDTH = 800
HEIGHT = 600
GRID_SIZE = 20
HALF_GRID = GRID_SIZE // 2
SNAKE_SPEED = 12
TOP_PANEL_HEIGHT = 80
ARENA_X = 40
ARENA_Y = TOP_PANEL_HEIGHT
ARENA_WIDTH = 720
ARENA_HEIGHT = 500
ARENA_RIGHT = ARENA_X + ARENA_WIDTH
ARENA_BOTTOM = ARENA_Y + ARENA_HEIGHT

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Snake - PBO - Jermy")

BLACK = (15, 18, 28)
WHITE = (245, 245, 245)
RED = (220, 60, 60)
GREEN = (70, 200, 120)
GREEN_HEAD = (110, 240, 150)
GRAY = (170, 170, 170)
BORDER = (230, 230, 230)

clock = pygame.time.Clock()
title_font = pygame.font.SysFont("bahnschrift", 52)
menu_font = pygame.font.SysFont("bahnschrift", 32)
score_font = pygame.font.SysFont("comicsansms", 32)

def draw_text(text, font, color, center):
    surface = font.render(text, True, color)
    rect = surface.get_rect(center=center)
    screen.blit(surface, rect)

def show_score(value):
    score_text = score_font.render(f"Skor: {value}", True, WHITE)
    screen.blit(score_text, (ARENA_X, 20))

def draw_playfield():
    arena_rect = pygame.Rect(ARENA_X, ARENA_Y, ARENA_WIDTH, ARENA_HEIGHT)
    pygame.draw.rect(screen, BORDER, arena_rect, 3, border_radius=8)

def draw_snake(snake_list):
    for index, segment in enumerate(snake_list):
        color = GREEN_HEAD if index == len(snake_list) - 1 else GREEN
        center = (int(segment[0]) + HALF_GRID, int(segment[1]) + HALF_GRID)
        pygame.draw.circle(screen, color, center, HALF_GRID - 2)

def draw_food(food_pos):
    center = (int(food_pos[0]) + HALF_GRID, int(food_pos[1]) + HALF_GRID)
    pygame.draw.circle(screen, RED, center, HALF_GRID - 2)

def random_food_position():
    x = random.randrange(ARENA_X, ARENA_RIGHT, GRID_SIZE)
    y = random.randrange(ARENA_Y, ARENA_BOTTOM, GRID_SIZE)
    return [x, y]

def start_menu():
    while True:
        screen.fill(BLACK)
        draw_text("SNAKE GAME", title_font, WHITE, (WIDTH // 2, HEIGHT // 3))
        draw_text("ENTER = Start", menu_font, GREEN, (WIDTH // 2, HEIGHT // 2))
        draw_text("ESC = Exit", menu_font, GRAY, (WIDTH // 2, HEIGHT // 2 + 50))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        clock.tick(15)

def game_over_menu(score):
    while True:
        screen.fill(BLACK)
        draw_text("GAME OVER", title_font, RED, (WIDTH // 2, HEIGHT // 3))
        draw_text(f"Skor Kamu: {score}", menu_font, WHITE, (WIDTH // 2, HEIGHT // 2 - 10))
        draw_text("R = Try Again", menu_font, GREEN, (WIDTH // 2, HEIGHT // 2 + 50))
        draw_text("ESC = Exit", menu_font, GRAY, (WIDTH // 2, HEIGHT // 2 + 95))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_ESCAPE:
                    return False

        clock.tick(15)

def play_game():
    x1 = ARENA_X + (ARENA_WIDTH // 2 // GRID_SIZE) * GRID_SIZE
    y1 = ARENA_Y + (ARENA_HEIGHT // 2 // GRID_SIZE) * GRID_SIZE
    x1_change = 0
    y1_change = 0

    snake_list = []
    snake_length = 1
    food_pos = random_food_position()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x1_change == 0:
                    x1_change = -GRID_SIZE
                    y1_change = 0
                elif event.key == pygame.K_RIGHT and x1_change == 0:
                    x1_change = GRID_SIZE
                    y1_change = 0
                elif event.key == pygame.K_UP and y1_change == 0:
                    y1_change = -GRID_SIZE
                    x1_change = 0
                elif event.key == pygame.K_DOWN and y1_change == 0:
                    y1_change = GRID_SIZE
                    x1_change = 0

        x1 += x1_change
        y1 += y1_change

        if x1 < ARENA_X or x1 >= ARENA_RIGHT or y1 < ARENA_Y or y1 >= ARENA_BOTTOM:
            return snake_length - 1

        snake_head = [x1, y1]
        snake_list.append(snake_head)
        if len(snake_list) > snake_length:
            del snake_list[0]

        if snake_head in snake_list[:-1]:
            return snake_length - 1

        if x1 == food_pos[0] and y1 == food_pos[1]:
            snake_length += 1
            food_pos = random_food_position()
            while food_pos in snake_list:
                food_pos = random_food_position()

        screen.fill(BLACK)
        draw_playfield()
        draw_food(food_pos)
        draw_snake(snake_list)
        show_score(snake_length - 1)
        pygame.display.update()

        clock.tick(SNAKE_SPEED)

def main():
    while True:
        start_menu()
        score = play_game()
        if not game_over_menu(score):
            break

    pygame.quit()
    sys.exit()

main()