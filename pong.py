import pygame
import random

# Window size
SCREEN_WIDTH = 960
SCREEN_HEIGHT = 720

# Colors
COLOR_BLACK = (0, 0, 0)
COLOR_WHITE = (255, 255, 255)

def game_over_screen(screen):
    font = pygame.font.SysFont('Consolas', 40)

    screen.fill(COLOR_BLACK)
    text = font.render("GAME OVER!", True, COLOR_WHITE)
    text2 = font.render("Press SPACE to Restart", True, COLOR_WHITE)
    text3 = font.render("Press ESC to Quit", True, COLOR_WHITE)

    screen.blit(text, (SCREEN_WIDTH//2 - 120, SCREEN_HEIGHT//2 - 60))
    screen.blit(text2, (SCREEN_WIDTH//2 - 200, SCREEN_HEIGHT//2))
    screen.blit(text3, (SCREEN_WIDTH//2 - 160, SCREEN_HEIGHT//2 + 60))

    pygame.display.update()

    # Wait here until user presses a key
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    waiting = False   # restart
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    quit()


def main():
    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('Pong')

    clock = pygame.time.Clock()

    while True:   # whole game restart loop
        started = False

        # Paddles
        paddle_1_rect = pygame.Rect(30, SCREEN_HEIGHT // 2 - 50, 7, 100)
        paddle_2_rect = pygame.Rect(SCREEN_WIDTH - 50, SCREEN_HEIGHT // 2 - 50, 7, 100)

        paddle_1_move = 0
        paddle_2_move = 0

        # Ball
        ball_rect = pygame.Rect(
            SCREEN_WIDTH // 2 - 12,
            SCREEN_HEIGHT // 2 - 12,
            25, 25
        )

        ball_accel_x = random.choice([-0.15, 0.15])
        ball_accel_y = random.choice([-0.15, 0.15])

        # -------- GAME LOOP --------
        while True:
            screen.fill(COLOR_BLACK)

            # START screen
            if not started:
                font = pygame.font.SysFont('Consolas', 30)
                text = font.render('Press Space to Start', True, COLOR_WHITE)
                text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
                screen.blit(text, text_rect)

                pygame.display.flip()
                clock.tick(60)

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        return
                    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                        started = True
                continue

            delta_time = clock.tick(60)

            # EVENTS
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_w:
                        paddle_1_move = -0.5
                    if event.key == pygame.K_s:
                        paddle_1_move = 0.5
                    if event.key == pygame.K_UP:
                        paddle_2_move = -0.5
                    if event.key == pygame.K_DOWN:
                        paddle_2_move = 0.5
                if event.type == pygame.KEYUP:
                    if event.key in (pygame.K_w, pygame.K_s):
                        paddle_1_move = 0
                    if event.key in (pygame.K_UP, pygame.K_DOWN):
                        paddle_2_move = 0

            # MOVE PADDLES
            paddle_1_rect.top += paddle_1_move * delta_time
            paddle_2_rect.top += paddle_2_move * delta_time

            paddle_1_rect.top = max(0, min(SCREEN_HEIGHT - 100, paddle_1_rect.top))
            paddle_2_rect.top = max(0, min(SCREEN_HEIGHT - 100, paddle_2_rect.top))

            # MOVE BALL
            ball_rect.left += ball_accel_x * delta_time
            ball_rect.top += ball_accel_y * delta_time

            # TOP / BOTTOM bounce
            if ball_rect.top <= 0:
                ball_accel_y *= -1
                ball_rect.top = 0

            if ball_rect.bottom >= SCREEN_HEIGHT:
                ball_accel_y *= -1
                ball_rect.bottom = SCREEN_HEIGHT

            # OUT OF BOUNDS = GAME OVER
            if ball_rect.left <= 0 or ball_rect.right >= SCREEN_WIDTH:
                game_over_screen(screen)
                break   # Exit inner loop → restart outer loop

            # PADDLE COLLISIONS
            if paddle_1_rect.colliderect(ball_rect) and ball_accel_x < 0:
                ball_accel_x *= -1
                ball_rect.left = paddle_1_rect.right + 1

            if paddle_2_rect.colliderect(ball_rect) and ball_accel_x > 0:
                ball_accel_x *= -1
                ball_rect.right = paddle_2_rect.left - 1

            # DRAW
            pygame.draw.rect(screen, COLOR_WHITE, paddle_1_rect)
            pygame.draw.rect(screen, COLOR_WHITE, paddle_2_rect)
            pygame.draw.rect(screen, COLOR_WHITE, ball_rect)

            pygame.display.update()


if __name__ == '__main__':
    main()

