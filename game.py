"""Paddle and Ball game objects."""

import random

import pygame

from constants import (
    BALL_SIZE,
    BALL_SPEED,
    GAME_HEIGHT,
    GAME_WIDTH,
    PADDLE_HEIGHT,
    PADDLE_SPEED,
    PADDLE_WIDTH,
    WHITE,
)


class Paddle:
    def __init__(self, x):
        self.rect = pygame.Rect(x, GAME_HEIGHT // 2 - PADDLE_HEIGHT // 2, PADDLE_WIDTH, PADDLE_HEIGHT)
        self.speed = PADDLE_SPEED

    def move(self, direction):
        self.rect.y += self.speed * direction
        self.rect.y = max(0, min(GAME_HEIGHT - PADDLE_HEIGHT, self.rect.y))

    def draw(self, surface, scale_x, scale_y, uniform_scale):
        x = int(self.rect.x * scale_x)
        y = int(self.rect.y * scale_y)
        w = max(1, int(PADDLE_WIDTH * uniform_scale))
        h = max(1, int(PADDLE_HEIGHT * uniform_scale))
        pygame.draw.rect(surface, WHITE, (x, y, w, h))


class Ball:
    def __init__(self):
        self.reset()

    def reset(self, direction=None):
        self.rect = pygame.Rect(
            GAME_WIDTH // 2 - BALL_SIZE // 2,
            GAME_HEIGHT // 2 - BALL_SIZE // 2,
            BALL_SIZE,
            BALL_SIZE,
        )
        if direction is None:
            direction = random.choice([-1, 1])
        self.dx = BALL_SPEED * direction
        self.dy = BALL_SPEED * random.uniform(-0.5, 0.5)

    def move(self):
        self.rect.x += self.dx
        self.rect.y += self.dy

    def bounce_y(self):
        self.dy *= -1

    def bounce_x(self):
        self.dx *= -1

    def draw(self, surface, scale_x, scale_y, uniform_scale):
        cx = int(self.rect.centerx * scale_x)
        cy = int(self.rect.centery * scale_y)
        size = max(1, int(BALL_SIZE * uniform_scale))
        x = cx - size // 2
        y = cy - size // 2
        pygame.draw.rect(surface, WHITE, (x, y, size, size))
