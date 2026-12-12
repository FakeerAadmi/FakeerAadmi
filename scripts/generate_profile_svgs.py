#!/usr/bin/env python3
"""Generates minimalist dark/light SVGs for FakeerAadmi's GitHub profile:
- header-{dark,light}.svg
- stats-{dark,light}.svg
- chess-1-{dark,light}.svg
- chess-2-{dark,light}.svg
"""

import os

OUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
os.makedirs(OUT_DIR, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0d1117",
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
        "bg": "#ffffff",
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

# Clean Staunton-inspired silhouettes on a 45x45 viewBox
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


def render_header(theme_name):
    t = THEMES[theme_name]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="148" viewBox="0 0 840 148" fill="none">
  <rect x="0.5" y="0.5" width="839" height="147" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>
  <text x="36" y="60" fill="{t["text"]}" font-family="Georgia, 'Times New Roman', serif" font-size="36" font-weight="400" letter-spacing="-0.5">Shreyas Kulthe</text>
  <text x="804" y="54" text-anchor="end" fill="{t["muted"]}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="13">@FakeerAadmi · Nashik, IN</text>
  <line x1="36" y1="82" x2="804" y2="82" stroke="{t["border"]}" stroke-width="1"/>
  <text x="36" y="114" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif" font-size="15">Psychologist by training. Hardware &amp; frontend tinkerer by questionable life choices.</text>
</svg>'''
    with open(os.path.join(OUT_DIR, f"header-{theme_name}.svg"), "w") as f:
        f.write(svg)


def render_stats(theme_name):
    t = THEMES[theme_name]
    langs = [
        ("TypeScript", 35, "#3178c6"),
        ("Kotlin", 18, "#A97BFF"),
        ("JavaScript", 18, "#f1e05a"),
        ("HTML / CSS", 14, "#e34c26"),
        ("C++ / Java / Shell", 15, "#8b949e"),
    ]
    bar_x, bar_y, bar_w = 36, 126, 768
    bar_rects = []
    cur_x = bar_x
    for name, pct, color in langs:
        w = round(bar_w * pct / 100, 1)
        bar_rects.append(f'<rect x="{cur_x}" y="{bar_y}" width="{w}" height="8" fill="{color}"/>')
        cur_x += w

    legend_items = []
    lx = 36
    for name, pct, color in langs:
        legend_items.append(f'<circle cx="{lx + 4}" cy="154" r="4" fill="{color}"/>')
        legend_items.append(f'<text x="{lx + 14}" y="158" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12">{name} {pct}%</text>')
        lx += 148

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="840" height="184" viewBox="0 0 840 184" fill="none">
  <rect x="0.5" y="0.5" width="839" height="183" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>
  <text x="36" y="38" fill="{t["muted"]}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12" letter-spacing="0.8">TELEMETRY</text>
  <text x="804" y="38" text-anchor="end" fill="{t["muted"]}" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="12">LAST 12 MONTHS</text>

  <text x="36" y="82" fill="{t["text"]}" font-family="Georgia, serif" font-size="32">226</text>
  <text x="36" y="102" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12">Contributions</text>

  <text x="292" y="82" fill="{t["text"]}" font-family="Georgia, serif" font-size="32">214</text>
  <text x="292" y="102" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12">Commits shipped</text>

  <text x="548" y="82" fill="{t["text"]}" font-family="Georgia, serif" font-size="32">23</text>
  <text x="548" y="102" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="12">Public repositories</text>

  <clipPath id="bar-clip"><rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="8" rx="4"/></clipPath>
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


def render_chess(theme_name, idx, fen, title, subtitle, highlights):
    t = THEMES[theme_name]
    board = parse_fen(fen)
    sq = 40
    ox, oy = 32, 54
    hi_set = set(highlights)

    squares_svg = []
    pieces_svg = []
    coords_svg = []

    files = "abcdefgh"
    for r in range(8):
        coords_svg.append(f'<text x="18" y="{oy + r * sq + 25}" text-anchor="middle" fill="{t["muted"]}" font-family="ui-monospace, Menlo, monospace" font-size="11">{8 - r}</text>')
        for c in range(8):
            if r == 7:
                coords_svg.append(f'<text x="{ox + c * sq + 20}" y="{oy + 8 * sq + 18}" text-anchor="middle" fill="{t["muted"]}" font-family="ui-monospace, Menlo, monospace" font-size="11">{files[c]}</text>')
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

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="384" height="422" viewBox="0 0 384 422" fill="none">
  <rect x="0.5" y="0.5" width="383" height="421" rx="14" fill="{t["card"]}" stroke="{t["border"]}"/>
  <text x="32" y="28" fill="{t["text"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="13" font-weight="600">{title}</text>
  <text x="352" y="28" text-anchor="end" fill="{t["muted"]}" font-family="ui-monospace, Menlo, monospace" font-size="11">{subtitle}</text>
  <rect x="{ox - 0.5}" y="{oy - 0.5}" width="{8 * sq + 1}" height="{8 * sq + 1}" stroke="{t["border"]}"/>
  {"".join(squares_svg)}
  {"".join(pieces_svg)}
  {"".join(coords_svg)}
  <text x="32" y="406" fill="{t["muted"]}" font-family="-apple-system, BlinkMacSystemFont, sans-serif" font-size="11.5">{ "Black to play · opposite-side castling" if idx == 1 else "White to play · central tension" }</text>
</svg>'''
    with open(os.path.join(OUT_DIR, f"chess-{idx}-{theme_name}.svg"), "w") as f:
        f.write(svg)


def main():
    for theme in ("dark", "light"):
        render_header(theme)
        render_stats(theme)
        render_chess(
            theme,
            1,
            "r3k2r/1p1nbppp/p2ppn2/8/3NP1P1/2N1BP2/PPPQ3P/2KR1B1R b kq - 2 13",
            "Board I · Sicilian Najdorf",
            "Move 13",
            ["d1", "c1"],
        )
        render_chess(
            theme,
            2,
            "2r2rk1/1b1nbppp/pq2pn2/1p6/3BP3/1BN2N2/PPPQ1PPP/3R1RK1 w - - 4 15",
            "Board II · Queen's Gambit",
            "Move 15",
            ["c8", "b6"],
        )
    print("Generated all SVGs in", OUT_DIR)


if __name__ == "__main__":
    main()
