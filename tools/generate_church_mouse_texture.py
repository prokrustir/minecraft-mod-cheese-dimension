#!/usr/bin/env python3
"""Paints the 64x64 texture of the Church Mouse (a mouse priest in a black cassock).

Usage: python3 tools/generate_church_mouse_texture.py src/main/resources/assets/cheesedimension/textures/entity [preview.png]

The uv layout must match client/ChurchMouseModel.java: the standard biped parts in the top half
(head 0,0; body 16,16; arms 40,16; legs 0,16), ears 0,32, snout 12,32, tail 22,32, cap 0,42 and
the cassock 32,42. Reuses the helpers of generate_christmas_mouse_textures.py.
"""
import sys

import generate_christmas_mouse_textures as base
from generate_christmas_mouse_textures import (ARM, BLACK, BODY, EAR, HEAD, LEG, SIDES, SNOUT, TAIL, H, W,
                                               Texture, faces, write_png)

CAP = faces(0, 42, 8, 2, 8)
CASSOCK = faces(32, 42, 9, 14, 5)

GREY_FUR = [(150, 144, 138), (142, 136, 130), (158, 152, 146)]
EAR_INSIDE = [(196, 160, 156), (188, 152, 148)]
BLACK_CLOTH = [(34, 30, 32), (28, 25, 27), (40, 36, 38)]
WHITE = (240, 238, 230)
GOLD = [(222, 182, 60), (232, 196, 80)]


def church_mouse():
    t = Texture(77)
    t.paint(HEAD, GREY_FUR)
    t.face(GREY_FUR, (210, 140, 140))
    t.paint(SNOUT, GREY_FUR)
    t.paint(EAR, GREY_FUR)
    x0, y0, x1, y1 = EAR["front"]
    t.fill((x0 + 1, y0 + 1, x1 - 1, y1 - 1), EAR_INSIDE)
    t.paint(TAIL, [(176, 150, 148), (168, 142, 140)])
    # Thin round glasses over the bead eyes make him look stern.
    hx0, hy0, _, _ = HEAD["front"]
    for ex in (hx0 + 1, hx0 + 2, hx0 + 4, hx0 + 5):
        t.px(ex, hy0 + 3, (70, 60, 56))
    t.paint(CAP, BLACK_CLOTH)

    # Black jumper under the cassock with a white clerical collar at the neck.
    t.paint(BODY, BLACK_CLOTH)
    x0, y0, x1, y1 = BODY["front"]
    for x in range(x0 + 2, x1 - 2):             # white clerical collar
        t.px(x, y0, WHITE)
    for x in range(x0 + 3, x1 - 3):
        t.px(x, y0 + 1, WHITE)
    t.px(x0 + 3, y0 + 1, BLACK_CLOTH[0])
    t.px(x1 - 4, y0 + 1, BLACK_CLOTH[0])
    # Sleeves black, hands in grey fur.
    t.paint(ARM, BLACK_CLOTH, ("top",))
    t.rows(ARM, lambda r: GREY_FUR if r >= 10 else BLACK_CLOTH)
    t.fill(ARM["bottom"], GREY_FUR)
    t.paint(LEG, BLACK_CLOTH)

    # Cassock with a row of buttons down the front and a gold pectoral cross.
    t.paint(CASSOCK, BLACK_CLOTH)
    x0, y0, x1, y1 = CASSOCK["front"]
    cx = x0 + (x1 - x0) // 2
    for y in range(y0 + 1, y1):
        t.px(cx, y, (58, 52, 54))
    for y in range(y0 + 2, y1, 3):
        t.px(cx, y, (92, 84, 80))
    for dx, dy in ((0, 1), (0, 2), (0, 3), (-1, 2), (1, 2)):   # cross on the chest
        t.px(cx + dx, y0 + dy, GOLD[0])
    # White sash hem at the bottom of the front and back.
    for name in ("front", "back"):
        x0, y0, x1, y1 = CASSOCK[name]
        t.fill((x0, y1 - 1, x1, y1), [(70, 64, 66)])
    return t.img


def main():
    out = sys.argv[1]
    img = church_mouse()
    write_png(f"{out}/church_mouse.png", W, H, img)
    if len(sys.argv) > 2:
        scale = 8
        big = []
        for y in range(H * scale):
            for x in range(W * scale):
                p = img[(y // scale) * W + x // scale]
                big.append(p if p[3] else (40, 60, 40, 255))
        write_png(sys.argv[2], W * scale, H * scale, big)
    print("wrote church_mouse.png")


if __name__ == "__main__":
    main()
