#!/usr/bin/env python3
"""Generates ultra-minimal dark/light SVGs with vector-outlined Instrument Serif
glyphs (via fontTools SVGPathPen) so GitHub's Camo <img> proxy renders them
identically everywhere without external font loading.
"""

import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.varLib.instancer import instantiateVariableFont

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
FONT_PATH = "/tmp/Fraunces.ttf"
os.makedirs(OUT_DIR, exist_ok=True)

FONT = instantiateVariableFont(TTFont(FONT_PATH), {"opsz": 72, "wght": 500, "SOFT": 50, "WONK": 1})
CMAP = FONT.getBestCmap()
GLYPH_SET = FONT.getGlyphSet()
UNITS_PER_EM = FONT["head"].unitsPerEm
HMX = FONT["hmtx"].metrics

THEMES = {
    "dark": {
        "card": "#161b22",
        "border": "#30363d",
        "text": "#f0f6fc",
        "muted": "#8b949e",
        "sq_light": "#2b313a",
        "sq_dark": "#1b2028",
        "sq_hi": "#3b4c3b",
        "w_fill": "#f0f6fc",
        "w_stroke": "#161b22",
        "b_fill": "#1c2128",
        "b_stroke": "#cdd9e5",
    },
    "light": {
        "card": "#f6f8fa",
        "border": "#d0d7de",
        "text": "#1f2328",
        "muted": "#656d76",
        "sq_light": "#eaeef2",
        "sq_dark": "#afb8c1",
        "sq_hi": "#d4e8c4",
        "w_fill": "#ffffff",
        "w_stroke": "#1f2328",
        "b_fill": "#24292f",
        "b_stroke": "#24292f",
    },
}

PIECE_PATHS = {
    "K": [
        "M22.5 11.63V6M20 8h5",
        "M22.5 25s4.5-7.5 3-10.5c0 0-1-2.5-3-2.5s-3 2.5-3 2.5c-1.5 3 3 10.5 3 10.5",
        "M11.5 37c5.5 3.5 15.5 3.5 21 0v-7s9-4.5 6-10.5c-4-6.5-13.5-3.5-16 4V27v-3.5c-3.5-7.5-13-10.5-16-4-3 6 5 10 5 10V37z",
    ],
    "Q": [
        "M9 26c8.5-1.5 21-1.5 27 0l2-12-7 11V11l-5.5 13.5-3-15-3 15-5.5-14V25L7 14l2 12z",
        "M9 26c0 2 1.5 2 2.5 4 1 1.5 1 1 .5 3.5-1.5 1-1.5 2.5-1.5 2.5-1.5 1.5.5 2.5.5 2.5 6.5 1 16.5 1 23 0 0 0 1.5-1 0-2.5 0 0 .5-1.5-1-2.5-.5-2.5-.5-2 .5-3.5 1-2 2.5-2 2.5-4-8.5-1.5-18.5-1.5-27 0z",
    ],
    "R": [
        "M9 39h27v-3H9v3zM12 36v-4h21v4H12zM11 14V9h4v2h5V9h5v2h5V9h4v5",
        "M34 14l-3 3H14l-3-3",
        "M31 17v12.5H14V17",
        "M31 29.5l1.5 2.5h-20l1.5-2.5",
    ],
    "B": [
        "M9 36c3.39-.97 10.11.43 13.5-2 3.39 2.43 10.11 1.03 13.5 2 0 0 1.65.54 3 2-.68.97-1.65.99-3 .5-3.39-.97-10.11.46-13.5-1-3.39 1.46-10.11.03-13.5 1-1.354.49-2.323.47-3-.5 1.354-1.94 3-2 3-2z",
        "M15 32c2.5 2.5 12.5 2.5 15 0 .5-1.5 0-2 0-2 0-2.5-2.5-4-2.5-4 5.5-1.5 6-11.5-5-15.5-11 4-10.5 14-5 15.5 0 0-2.5 1.5-2.5 4 0 0-.5.5 0 2z",
        "M25 8a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0z",
    ],
    "N": [
        "M22 10c10.5 1 16.5 8 16 29H15c0-9 10-6.5 8-21",
        "M24 18c.38 2.91-5.55 7.37-8 9-3 2-2.82 4.34-5 4-1.042-.94 1.41-3.04 0-3-1 0 .19 1.23-1 2-1 0-4.003 1-4-4 0-2 6-12 6-12s1.89-1.9 2-3.5c-.73-.994-.5-2-.5-3 1-1 3 2.5 3 2.5h2s.78-1.992 2.5-3c1 0 1 3 1 3",
    ],
    "P": [
        "M22.5 9c-2.21 0-4 1.79-4 4 0 .89.29 1.71.78 2.38C17.33 16.5 16 18.59 16 21c0 2.03.94 3.84 2.41 5.03-3 1.06-7.41 5.55-7.41 13.47h23c0-7.92-4.41-12.41-7.41-13.47 1.47-1.19 2.41-3 2.41-5.03 0-2.41-1.33-4.5-3.28-5.62.49-.67.78-1.49.78-2.38 0-2.21-1.79-4-4-4z",
    ],
}


def serif_paths(text, x, y, font_size, fill):
    scale = font_size / UNITS_PER_EM
    cursor_x = 0.0
    paths = []
    for ch in text:
        gname = CMAP.get(ord(ch))
        if not gname:
            continue
        pen = SVGPathPen(GLYPH_SET)
        GLYPH_SET[gname].draw(pen)
        d = pen.getCommands()
        if d:
            tx = x + cursor_x * scale
            paths.append(
                f'<path d="{d}" fill="{fill}" transform="translate({tx:.2f},{y:.2f}) scale({scale:.5f},{-scale:.5f})"/>'
            )
        adv, _ = HMX[gname]
        cursor_x += adv
    return "".join(paths)


def render_hero(theme_name):
    t = THEMES[theme_name]
    glyphs = serif_paths("skult", 0, 56, 56, t["text"])
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="96" viewBox="0 0 840 96" fill="none">
  {glyphs}
  <text x="2" y="84" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="14.5">Psychologist by training. Unqualified tinkerer by compulsion.</text>
</svg>'''
    with open(os.path.join(OUT_DIR, f"hero-{theme_name}.svg"), "w") as f:
        f.write(svg)


def render_heading(theme_name, slug, label):
    t = THEMES[theme_name]
    glyphs = serif_paths(label, 0, 28, 30, t["text"])
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="38" viewBox="0 0 840 38" fill="none">
  {glyphs}
</svg>'''
    with open(os.path.join(OUT_DIR, f"heading-{slug}-{theme_name}.svg"), "w") as f:
        f.write(svg)


def render_stats(theme_name):
    t = THEMES[theme_name]
    langs = [
        ("TypeScript", 35, "#3178c6"),
        ("Kotlin", 18, "#A97BFF"),
        ("JavaScript", 18, "#f1e05a"),
        ("HTML / CSS", 14, "#e34c26"),
        ("Other", 15, "#8b949e"),
    ]
    bar_x, bar_y, bar_w = 36, 98, 768
    bar_rects = []
    cur_x = bar_x
    for _name, pct, color in langs:
        w = round(bar_w * pct / 100, 1)
        bar_rects.append(f'<rect x="{cur_x}" y="{bar_y}" width="{w}" height="6" fill="{color}"/>')
        cur_x += w

    legend_items = []
    lx = 36
    for name, pct, color in langs:
        legend_items.append(f'<circle cx="{lx + 4}" cy="126" r="3.5" fill="{color}"/>')
        legend_items.append(f'<text x="{lx + 13}" y="130" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11.5">{name} {pct}%</text>')
        lx += 132

    n1 = serif_paths("226", 36, 54, 38, t["text"])
    n2 = serif_paths("214", 292, 54, 38, t["text"])
    n3 = serif_paths("23", 548, 54, 38, t["text"])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="152" viewBox="0 0 840 152" fill="none">
  <rect x="0.5" y="0.5" width="839" height="151" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>

  {n1}
  <text x="36" y="74" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12">Contributions</text>

  {n2}
  <text x="292" y="74" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12">Commits</text>

  {n3}
  <text x="548" y="74" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12">Repositories</text>

  <clipPath id="bar-clip"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="6" rx="3"/></clipPath>
  <g clip-path="url(#bar-clip)">{"".join(bar_rects)}</g>
  {"".join(legend_items)}
</svg>'''
    with open(os.path.join(OUT_DIR, f"stats-{theme_name}.svg"), "w") as f:
        f.write(svg)


def parse_fen(fen):
    board = []
    for row in fen.split(" ")[0].split("/"):
        r = []
        for ch in row:
            if ch.isdigit():
                r.extend([None] * int(ch))
            else:
                r.append(ch)
        board.append(r)
    return board


def render_chess(theme_name, idx, fen, caption, highlights):
    t = THEMES[theme_name]
    board = parse_fen(fen)
    sq = 40
    ox, oy = 32, 24
    hi_set = set(highlights)

    squares_svg = []
    pieces_svg = []
    coords_svg = []

    files = "abcdefgh"
    for r in range(8):
        coords_svg.append(f'<text x="18" y="{oy + r * sq + 25}" text-anchor="middle" fill="{t["muted"]}" font-family="ui-monospace, Menlo, monospace" font-size="10.5">{8 - r}</text>')
        for c in range(8):
            if r == 7:
                coords_svg.append(f'<text x="{ox + c * sq + 20}" y="{oy + 8 * sq + 17}" text-anchor="middle" fill="{t["muted"]}" font-family="ui-monospace, Menlo, monospace" font-size="10.5">{files[c]}</text>')
            coord = f"{files[c]}{8 - r}"
            x, y = ox + c * sq, oy + r * sq
            is_light = (r + c) % 2 == 0
            fill = t["sq_hi"] if coord in hi_set else (t["sq_light"] if is_light else t["sq_dark"])
            squares_svg.append(f'<rect x="{x}" y="{y}" width="{sq}" height="{sq}" fill="{fill}"/>')

            p = board[r][c]
            if p:
                is_white = p.isupper()
                pfill = t["w_fill"] if is_white else t["b_fill"]
                pstroke = t["w_stroke"] if is_white else t["b_stroke"]
                paths = PIECE_PATHS[p.upper()]
                scale = sq / 45.0
                path_els = "".join(
                    f'<path d="{d}" fill="{pfill}" stroke="{pstroke}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>'
                    for d in paths
                )
                pieces_svg.append(f'<g transform="translate({x},{y}) scale({scale:.4f})">{path_els}</g>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="384" height="390" viewBox="0 0 384 390" fill="none">
  <rect x="0.5" y="0.5" width="383" height="389" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>
  <rect x="{ox - 0.5}" y="{oy - 0.5}" width="{8 * sq + 1}" height="{8 * sq + 1}" stroke="{t["border"]}"/>
  {"".join(squares_svg)}
  {"".join(pieces_svg)}
  {"".join(coords_svg)}
  <text x="32" y="376" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11.5">{caption}</text>
</svg>'''
    with open(os.path.join(OUT_DIR, f"chess-{idx}-{theme_name}.svg"), "w") as f:
        f.write(svg)


def main():
    for theme in ("dark", "light"):
        render_hero(theme)
        render_heading(theme, "chess", "Two Games in Progress")
        render_heading(theme, "work", "Selected Work")
        render_stats(theme)
        render_chess(
            theme,
            1,
            "r3k2r/1p1nbppp/p2ppn2/8/3NP1P1/2N1BP2/PPPQ3P/2KR1B1R b kq - 2 13",
            "Black to move · 13... — things are about to get unpleasantly sharp.",
            ["d1", "c1"],
        )
        render_chess(
            theme,
            2,
            "2r2rk1/1b1nbppp/pq2pn2/1p6/3BP3/1BN2N2/PPPQ1PPP/3R1RK1 w - - 4 15",
            "White to move · 15. — someone is quietly running out of squares.",
            ["c8", "b6"],
        )
    print("Generated vector-outlined Instrument Serif SVGs in", OUT_DIR)


if __name__ == "__main__":
    main()
