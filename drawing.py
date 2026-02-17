"""Drawing helpers: icon, center line, score."""

import pygame

from bitmap_font import draw_retro_text, retro_text_size
from constants import (
    BITMAP_FONT_CHAR_H,
    CENTER_LINE_DASH_LENGTH,
    CENTER_LINE_GAP,
    CENTER_LINE_WIDTH,
    GAME_HEIGHT,
    GAME_WIDTH,
    LOGICAL_PROMPT_HEIGHT,
    LOGICAL_SCORE_HEIGHT,
    PADDLE_MARGIN,
    SCORE_OFFSET,
    SCORE_Y,
    BLACK,
    CONTROLS_Y,
    DARK_GRAY,
    ICON_BALL_SIZE,
    ICON_DASH_HEIGHT,
    ICON_DASH_WIDTH,
    ICON_DASH_Y_START,
    ICON_DASH_Y_STEP,
    ICON_MARGIN,
    ICON_PADDLE_HEIGHT,
    ICON_PADDLE_WIDTH,
    ICON_SIZE,
    PROMPT_BOTTOM_OFFSET,
    PROMPT_GRAY,
    PROMPT_RECT_PADDING_X,
    PROMPT_RECT_PADDING_Y,
    WHITE,
)


def make_icon():
    """Create a Pong-style window icon (paddles, center line, ball)."""
    s = pygame.Surface((ICON_SIZE, ICON_SIZE))
    s.fill(BLACK)
    pygame.draw.rect(s, WHITE, (ICON_MARGIN, (ICON_SIZE - ICON_PADDLE_HEIGHT) // 2, ICON_PADDLE_WIDTH, ICON_PADDLE_HEIGHT))
    pygame.draw.rect(s, WHITE, (ICON_SIZE - ICON_MARGIN - ICON_PADDLE_WIDTH, (ICON_SIZE - ICON_PADDLE_HEIGHT) // 2, ICON_PADDLE_WIDTH, ICON_PADDLE_HEIGHT))
    cx = ICON_SIZE // 2 - 1
    for y in range(ICON_DASH_Y_START, ICON_SIZE, ICON_DASH_Y_STEP):
        pygame.draw.rect(s, DARK_GRAY, (cx, y, ICON_DASH_WIDTH, ICON_DASH_HEIGHT))
    ball_xy = ICON_SIZE // 2 - ICON_BALL_SIZE // 2
    pygame.draw.rect(s, WHITE, (ball_xy, ball_xy, ICON_BALL_SIZE, ICON_BALL_SIZE))
    return s


def draw_center_line(surface, scale_x, scale_y, uniform_scale):
    line_width = max(1, int(CENTER_LINE_WIDTH * uniform_scale))
    line_x = int((GAME_WIDTH // 2 - CENTER_LINE_WIDTH // 2) * scale_x)
    dash_h = int(CENTER_LINE_DASH_LENGTH * uniform_scale)
    y = 0
    while y < GAME_HEIGHT:
        rect_y = int(y * scale_y)
        pygame.draw.rect(surface, DARK_GRAY, (line_x, rect_y, line_width, dash_h))
        y += CENTER_LINE_DASH_LENGTH + CENTER_LINE_GAP


def draw_score(surface, score1, score2, scale_x, scale_y, uniform_scale):
    center_x = GAME_WIDTH // 2
    scale_score = max(1, int(LOGICAL_SCORE_HEIGHT / BITMAP_FONT_CHAR_H * uniform_scale))
    s1, s2 = str(score1), str(score2)
    w1, _ = retro_text_size(s1, scale_score)
    x1 = int((center_x - SCORE_OFFSET) * scale_x - w1)
    x2 = int((center_x + SCORE_OFFSET) * scale_x)
    y_pos = int(SCORE_Y * scale_y)
    draw_retro_text(surface, x1, y_pos, s1, WHITE, scale_score)
    draw_retro_text(surface, x2, y_pos, s2, WHITE, scale_score)


def draw_controls_and_prompt(surface, scale_x, scale_y, uniform_scale, display_w, show_serve_prompt):
    """Draw P1/P2 labels and optionally the serve prompt at bottom."""
    scale_retro = max(1, int((LOGICAL_PROMPT_HEIGHT / BITMAP_FONT_CHAR_H) * uniform_scale))
    draw_retro_text(surface, int(PADDLE_MARGIN * scale_x), int(CONTROLS_Y * scale_y), "P1: W S", PROMPT_GRAY, scale_retro)
    w2, _ = retro_text_size("P2: UP DOWN", scale_retro)
    draw_retro_text(surface, int((GAME_WIDTH - PADDLE_MARGIN) * scale_x - w2), int(CONTROLS_Y * scale_y), "P2: UP DOWN", PROMPT_GRAY, scale_retro)

    if show_serve_prompt:
        prompt_str = "SPACE SERVE | R RESET | F11 FULLSCREEN"
        pw, ph = retro_text_size(prompt_str, scale_retro)
        prompt_x = (display_w - pw) // 2
        prompt_y = int((GAME_HEIGHT - PROMPT_BOTTOM_OFFSET) * scale_y - ph)
        pygame.draw.rect(surface, BLACK, (prompt_x - PROMPT_RECT_PADDING_X, prompt_y - PROMPT_RECT_PADDING_Y, pw + 2 * PROMPT_RECT_PADDING_X, ph + 2 * PROMPT_RECT_PADDING_Y))
        draw_retro_text(surface, prompt_x, prompt_y, prompt_str, PROMPT_GRAY, scale_retro)
