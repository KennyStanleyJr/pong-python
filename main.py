"""
Classic Pong - Two player arcade game.
Controls: Player 1 (left) W/S, Player 2 (right) Up/Down. Space serve, R reset score, F11 fullscreen.
"""

import sys

import pygame

from constants import (
    BALL_SIZE,
    BALL_SPEED,
    FPS,
    GAME_HEIGHT,
    GAME_WIDTH,
    PADDLE_ANGLE_FACTOR,
    PADDLE_HEIGHT,
    PADDLE_MARGIN,
    PADDLE_WIDTH,
    BLACK,
    DISPLAY_FLAGS,
)
from drawing import draw_center_line, draw_controls_and_prompt, draw_score, make_icon
from game import Ball, Paddle


def main():
    pygame.init()
    pygame.display.set_caption("Pong")

    fullscreen = False
    display_size = (GAME_WIDTH, GAME_HEIGHT)
    screen = pygame.display.set_mode(display_size, DISPLAY_FLAGS)
    pygame.display.set_icon(make_icon())

    clock = pygame.time.Clock()
    paddle1 = Paddle(PADDLE_MARGIN)
    paddle2 = Paddle(GAME_WIDTH - PADDLE_MARGIN - PADDLE_WIDTH)
    ball = Ball()

    score1 = 0
    score2 = 0
    ball.reset()
    ball.dx = 0
    ball.dy = 0
    serve_direction = 1

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.VIDEORESIZE and not fullscreen:
                display_size = (event.w, event.h)
                screen = pygame.display.set_mode(display_size, DISPLAY_FLAGS)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE and fullscreen:
                    fullscreen = False
                    display_size = windowed_size
                    screen = pygame.display.set_mode(display_size, DISPLAY_FLAGS)
                elif event.key == pygame.K_F11:
                    fullscreen = not fullscreen
                    if fullscreen:
                        windowed_size = display_size
                        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN | pygame.DOUBLEBUF)
                        display_size = screen.get_size()
                    else:
                        display_size = windowed_size
                        screen = pygame.display.set_mode(display_size, DISPLAY_FLAGS)
                elif event.key == pygame.K_SPACE and ball.dx == 0:
                    ball.reset(serve_direction)
                    serve_direction *= -1
                elif event.key == pygame.K_r:
                    score1 = 0
                    score2 = 0
                    ball.reset()
                    ball.dx = 0
                    ball.dy = 0
                    serve_direction = 1

        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            paddle1.move(-1)
        if keys[pygame.K_s]:
            paddle1.move(1)
        if keys[pygame.K_UP]:
            paddle2.move(-1)
        if keys[pygame.K_DOWN]:
            paddle2.move(1)

        if ball.dx != 0:
            ball.move()

            if ball.rect.top <= 0 or ball.rect.bottom >= GAME_HEIGHT:
                ball.bounce_y()

            scale_x = display_size[0] / GAME_WIDTH
            scale_y = display_size[1] / GAME_HEIGHT
            uniform_scale = min(scale_x, scale_y)
            penetration = BALL_SIZE / 2 - BALL_SIZE * uniform_scale / (2 * scale_x)

            if ball.dx > 0 and ball.rect.right >= paddle2.rect.left + penetration and ball.rect.colliderect(paddle2.rect):
                ball.bounce_x()
                ball.rect.right = paddle2.rect.left
                ball.dy = (ball.rect.centery - paddle2.rect.centery) / (PADDLE_HEIGHT / 2) * BALL_SPEED * PADDLE_ANGLE_FACTOR
            elif ball.dx < 0 and ball.rect.left <= paddle1.rect.right - penetration and ball.rect.colliderect(paddle1.rect):
                ball.bounce_x()
                ball.rect.left = paddle1.rect.right
                ball.dy = (ball.rect.centery - paddle1.rect.centery) / (PADDLE_HEIGHT / 2) * BALL_SPEED * PADDLE_ANGLE_FACTOR

            if ball.rect.left <= 0:
                score2 += 1
                serve_direction = -1
                ball.reset(serve_direction)
                ball.dx = 0
                ball.dy = 0
            if ball.rect.right >= GAME_WIDTH:
                score1 += 1
                serve_direction = 1
                ball.reset(serve_direction)
                ball.dx = 0
                ball.dy = 0

        display_w, display_h = display_size
        scale_x = display_w / GAME_WIDTH
        scale_y = display_h / GAME_HEIGHT
        uniform_scale = min(scale_x, scale_y)

        screen.fill(BLACK)
        draw_center_line(screen, scale_x, scale_y, uniform_scale)
        draw_score(screen, score1, score2, scale_x, scale_y, uniform_scale)
        paddle1.draw(screen, scale_x, scale_y, uniform_scale)
        paddle2.draw(screen, scale_x, scale_y, uniform_scale)
        ball.draw(screen, scale_x, scale_y, uniform_scale)
        draw_controls_and_prompt(screen, scale_x, scale_y, uniform_scale, display_w, ball.dx == 0)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
