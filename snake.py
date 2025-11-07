import pygame
import random


pygame.init()
pygame.mixer.init()


white = (255, 255, 255)
red = (255, 0, 0)
black = (0, 0, 0)
green = (0, 255, 0)
light_blue = (173, 216, 230)
dark_cyan = (54, 69, 79)

screen_width = 900
screen_height = 600

game_window = pygame.display.set_mode((screen_width, screen_height))

pygame.display.set_caption(" 🐍  SNAKE GAME")
pygame.display.update()


clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)


def text_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    game_window.blit(screen_text, [x, y])


def plot_snake(game_window, color, snk_list, snake_size):
    for i, (x, y) in enumerate(snk_list):
        if i == len(snk_list) - 1:  # Head
            # Draw a circular head
            pygame.draw.circle(game_window,color,(x + snake_size // 2,y + snake_size // 2),snake_size // 2)

            # Optional: add small eyes 👀
            eye_radius = 2
            pygame.draw.circle(game_window,white,(x + snake_size // 2 - 4,y + snake_size // 2 - 4),eye_radius)
            pygame.draw.circle(game_window,white,(x + snake_size // 2 + 4,y + snake_size // 2 - 4),eye_radius)
        else:  # Body
            pygame.draw.rect(game_window, color, [x, y, snake_size, snake_size])


# Load and scale background image
bg_img = pygame.image.load("bg_img.jpg")
bg_img1 = pygame.image.load("peakpx.jpg")
bg_img2 = pygame.image.load("bg_img2.webp")
bg_img = pygame.transform.scale(bg_img, (screen_width, screen_height))
bg_img1 = pygame.transform.scale(bg_img1, (screen_width, screen_height))
bg_img2 = pygame.transform.scale(bg_img2, (screen_width, screen_height))


# Load sounds
game = pygame.mixer.music.load("game_over.mp3")     # background music
snake_crash = pygame.mixer.Sound("crash.mp3")  # game over sound


def welcome():
    exit_game = False
    while not exit_game:
        # game_window.fill(light_blue)
        game_window.blit(bg_img1, (0, 0))
        text_screen("Welcome to Snake Game", dark_cyan, 340, 20)
        text_screen("Press Space bar to Play", red, 360, 540)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_loop()
        pygame.display.update()
        clock.tick(30)


def game_loop():
    exit_game = False
    game_over = False
    snake_x = 50
    snake_y = 50
    score = 0
    velocity_x = 0
    velocity_y = 0
    snake_size = 20
    food_size = 20
    food_x = random.randint(20, screen_width // 2)
    food_y = random.randint(20, screen_height // 2)
    snk_list = []
    snk_length = 1
    fps = 30
    pygame.mixer.music.play(-1)
    with open("score.txt", "r") as file:
        high_score = file.read()
    while not exit_game:
        if game_over:
            with open("score.txt", "w") as file:
                file.write(str(high_score))
            game_window.blit(bg_img, (0, 0))
            text_screen("Game Over! Press Enter To Continue", red, 350, 540)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        game_loop()
        else:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = 10
                        velocity_y = 0
                    if event.key == pygame.K_LEFT:
                        velocity_x = -10
                        velocity_y = 0
                    if event.key == pygame.K_UP:
                        velocity_y = -10
                        velocity_x = 0
                    if event.key == pygame.K_DOWN:
                        velocity_y = 10
                        velocity_x = 0

                    if event.key == pygame.K_q:
                        score += 5

            snake_x = snake_x + velocity_x
            snake_y = snake_y + velocity_y
            if abs(snake_x - food_x) < 10 and abs(snake_y - food_y) < 10:
                score += 10

                food_x = random.randint(0, screen_width)
                food_y = random.randint(0, screen_height)
                snk_length += 5

                if score > int(high_score):
                    high_score = score

            game_window.blit(bg_img2, (0, 0))
            text_screen(
                "Score: " +
                str(score) +
                "       High_score: " +
                str(high_score),
                red,
                5,
                5)
            pygame.draw.rect(
                game_window, green, [
                    snake_x, snake_y, snake_size, snake_size])

            head = []
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)

            if len(snk_list) > snk_length:
                del snk_list[0]

            if head in snk_list[:-1]:
                game_over = True
                game.play()
                pygame.mixer.music.stop()  # stop background music

            if snake_x < 0 or snake_x > screen_width or snake_y < 0 or snake_y > screen_height:

                game_over = True
                snake_crash.play()
                pygame.mixer.music.stop()

            plot_snake(game_window, black, snk_list, snake_size)
            pygame.draw.rect(
                game_window, red, [
                    food_x, food_y, food_size, food_size])
        pygame.display.update()
        clock.tick(fps)

    pygame.QUIT()
    quit()


welcome()
# game_loop()
