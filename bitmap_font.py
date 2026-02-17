"""5x7 bitmap font for retro-style text. No external font files."""

import pygame

from constants import BITMAP_FONT_CHAR_H, BITMAP_FONT_CHAR_W, BITMAP_FONT_SPACING

# 7 rows, 5 bits per row (bit 4=left, 0=right). Digits 0-9, A-Z, space, ':', '|'
_GLYPHS = {
    " ": (0, 0, 0, 0, 0, 0, 0),
    "0": (14, 17, 19, 21, 25, 17, 14),
    "1": (4, 12, 4, 4, 4, 4, 14),
    "2": (14, 17, 1, 2, 4, 8, 31),
    "3": (14, 17, 1, 6, 1, 17, 14),
    "4": (2, 6, 10, 18, 31, 2, 2),
    "5": (31, 16, 30, 1, 1, 17, 14),
    "6": (6, 8, 16, 30, 17, 17, 14),
    "7": (31, 1, 2, 4, 4, 4, 4),
    "8": (14, 17, 17, 14, 17, 17, 14),
    "9": (14, 17, 17, 15, 1, 2, 12),
    ":": (0, 12, 12, 0, 12, 12, 0),
    "|": (4, 4, 4, 4, 4, 4, 4),
    "A": (4, 10, 17, 17, 31, 17, 17),
    "B": (30, 17, 17, 30, 17, 17, 30),
    "C": (14, 17, 16, 16, 16, 17, 14),
    "D": (30, 17, 17, 17, 17, 17, 30),
    "E": (31, 16, 16, 30, 16, 16, 31),
    "F": (31, 16, 16, 30, 16, 16, 16),
    "G": (14, 17, 16, 23, 17, 17, 15),
    "H": (17, 17, 17, 31, 17, 17, 17),
    "I": (14, 4, 4, 4, 4, 4, 14),
    "J": (7, 2, 2, 2, 2, 18, 12),
    "K": (17, 18, 20, 24, 20, 18, 17),
    "L": (16, 16, 16, 16, 16, 16, 31),
    "M": (17, 27, 21, 17, 17, 17, 17),
    "N": (17, 17, 25, 21, 19, 17, 17),
    "O": (14, 17, 17, 17, 17, 17, 14),
    "P": (30, 17, 17, 30, 16, 16, 16),
    "Q": (14, 17, 17, 17, 21, 18, 13),
    "R": (30, 17, 17, 30, 18, 17, 17),
    "S": (14, 17, 16, 14, 1, 17, 14),
    "T": (31, 4, 4, 4, 4, 4, 4),
    "U": (17, 17, 17, 17, 17, 17, 14),
    "V": (17, 17, 17, 17, 10, 10, 4),
    "W": (17, 17, 17, 21, 21, 27, 17),
    "X": (17, 17, 10, 4, 10, 17, 17),
    "Y": (17, 17, 10, 4, 4, 4, 4),
    "Z": (31, 1, 2, 4, 8, 16, 31),
}


def draw_retro_text(surface, x, y, text, color, scale):
    """Draw text using the 5x7 bitmap font. scale = pixel size per font pixel."""
    scale = max(1, int(scale))
    char_w = (BITMAP_FONT_CHAR_W + BITMAP_FONT_SPACING) * scale
    for i, ch in enumerate(text.upper()):
        glyph = _GLYPHS.get(ch, _GLYPHS[" "])
        cx = int(x) + i * char_w
        for row in range(BITMAP_FONT_CHAR_H):
            for col in range(BITMAP_FONT_CHAR_W):
                if (glyph[row] >> (BITMAP_FONT_CHAR_W - 1 - col)) & 1:
                    px = cx + col * scale
                    py = int(y) + row * scale
                    pygame.draw.rect(surface, color, (px, py, scale, scale))


def retro_text_size(text, scale):
    """Return (width, height) in pixels for the given text at scale."""
    scale = max(1, int(scale))
    w = len(text) * (BITMAP_FONT_CHAR_W + BITMAP_FONT_SPACING) * scale
    h = BITMAP_FONT_CHAR_H * scale
    return (w, h)
