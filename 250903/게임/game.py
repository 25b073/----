import pygame
import sys

# 난이도별 설정값
DIFFICULTY_SETTINGS = {
    1: {"ball_dx": 4, "ball_dy": -4, "paddle_width": 100},
    2: {"ball_dx": 6, "ball_dy": -6, "paddle_width": 80},
    3: {"ball_dx": 8, "ball_dy": -8, "paddle_width": 60},
}

def draw_difficulty_screen(screen):
    screen.fill((0, 0, 0))
    font = pygame.font.SysFont(None, 48)
    title = font.render("Difficulty Level", True, (255, 255, 255))
    screen.blit(title, (80, 150))
    font2 = pygame.font.SysFont(None, 36)
    easy = font2.render("1: easy", True, (255, 255, 0))
    normal = font2.render("2: mormal", True, (0, 255, 0))
    hard = font2.render("3: hard", True, (255, 0, 0))
    screen.blit(easy, (180, 250))
    screen.blit(normal, (180, 300))
    screen.blit(hard, (180, 350))
    pygame.display.flip()

def select_difficulty_in_game(screen):
    while True:
        draw_difficulty_screen(screen)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    return 1
                elif event.key == pygame.K_2:
                    return 2
                elif event.key == pygame.K_3:
                    return 3

def show_game_over(screen):
    font = pygame.font.SysFont(None, 60)
    text = font.render("Game Over!", True, (255, 0, 0))
    rect = text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    screen.blit(text, rect)
    pygame.display.flip()
    pygame.time.wait(2000)

pygame.init()
WIDTH, HEIGHT = int(15 * 37.8), int(15 * 37.8)  # 1cm ≈ 37.8px, 15cm*15cm로 설정
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("벽돌깨기 게임")

difficulty = select_difficulty_in_game(screen)
settings = DIFFICULTY_SETTINGS[difficulty]
ball_dx, ball_dy = settings["ball_dx"], settings["ball_dy"]
PADDLE_WIDTH = settings["paddle_width"]

# 색상
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BRICK_COLOR = (255, 255, 0)    # 노랑색
PADDLE_COLOR = (0, 200, 200)
BALL_COLOR = (255, 0, 0)       # 빨간색

# 패들
PADDLE_HEIGHT = 15
paddle = pygame.Rect(WIDTH // 2 - PADDLE_WIDTH // 2, HEIGHT - 40, PADDLE_WIDTH, PADDLE_HEIGHT)
paddle_speed = 7

# 공
BALL_RADIUS = 10
ball = pygame.Rect(WIDTH // 2, HEIGHT // 2, BALL_RADIUS * 2, BALL_RADIUS * 2)

# 벽돌
BRICK_ROWS, BRICK_COLS = 20, 16
BRICK_WIDTH = WIDTH // BRICK_COLS
BRICK_HEIGHT = 20
bricks = []
for row in range(BRICK_ROWS):
    for col in range(BRICK_COLS):
        brick = pygame.Rect(
            col * BRICK_WIDTH,
            row * BRICK_HEIGHT + 40,
            BRICK_WIDTH - 2,
            BRICK_HEIGHT - 2
        )
        bricks.append(brick)

clock = pygame.time.Clock()
running = True

while running:
    screen.fill(WHITE)  # 배경색을 흰색으로 변경
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 패들 이동
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0:
        paddle.x -= paddle_speed
    if keys[pygame.K_RIGHT] and paddle.right < WIDTH:
        paddle.x += paddle_speed

    # 공 이동
    ball.x += ball_dx
    ball.y += ball_dy

    # 벽 충돌
    if ball.left <= 0 or ball.right >= WIDTH:
        ball_dx *= -1
    if ball.top <= 0:
        ball_dy *= -1
    if ball.bottom >= HEIGHT:
        # 게임 오버 화면 표시
        show_game_over(screen)
        running = False

    # 패들 충돌
    if ball.colliderect(paddle):
        ball_dy *= -1

    # 벽돌 충돌
    hit_index = ball.collidelist(bricks)
    if hit_index != -1:
        hit_brick = bricks.pop(hit_index)
        ball_dy *= -1

    # 그리기
    pygame.draw.rect(screen, PADDLE_COLOR, paddle)
    pygame.draw.ellipse(screen, BALL_COLOR, ball)
    for brick in bricks:
        pygame.draw.rect(screen, BRICK_COLOR, brick)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()