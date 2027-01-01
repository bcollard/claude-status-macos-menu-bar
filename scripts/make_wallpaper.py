#!/usr/bin/env python3
"""Draw the website's desktop wallpaper: the app's asterisk as a large bloom.

    /usr/bin/python3 scripts/make_wallpaper.py

Writes website/assets/wallpaper-{light,dark}.svg. The bloom is centred at
82% / 42% so it sits behind the dropdown in the hero.
"""
import os

W, H, CX, CY = 2400, 1500, 1968, 630
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "website", "assets")

# (length, half-width, rotation offset, shaded edge, middle, lit edge)
THEMES = {
    "light": {
        "sky": ("#8fb4ea", "#c9dcf6", "#f6dccb"),
        "rings": [
            (1010, 250, 22.5, "#d8532f", "#f0793f", "#ffb27a"),
            (800, 205, 0, "#e2622f", "#fb9350", "#ffd0a0"),
            (520, 140, 22.5, "#ee7a3c", "#ffb06c", "#ffe6c4"),
        ],
    },
    "dark": {
        "sky": ("#0b1026", "#161a3a", "#351c33"),
        "rings": [
            (1010, 250, 22.5, "#2c0f22", "#6e2428", "#b8482f"),
            (800, 205, 0, "#45141f", "#96372a", "#df6b3c"),
            (520, 140, 22.5, "#6b2222", "#c4532f", "#f79a57"),
        ],
    },
}


def petal(l, w):
    return (f"M0 0C{-w*.2:.0f} {-l*.2:.0f} {-w:.0f} {-l*.5:.0f} {-w*.86:.0f} {-l*.8:.0f}"
            f"C{-w*.72:.0f} {-l*1.06:.0f} {w*.72:.0f} {-l*1.06:.0f} {w*.86:.0f} {-l*.8:.0f}"
            f"C{w:.0f} {-l*.5:.0f} {w*.2:.0f} {-l*.2:.0f} 0 0Z")


for name, t in THEMES.items():
    a, b, c = t["sky"]
    defs = [f'<linearGradient id="s" x1="0" y1="0" x2=".5" y2="1"><stop offset="0" stop-color="{a}"/>'
            f'<stop offset=".6" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>']
    body = []
    for i, (l, w, off, lo, mid, hi) in enumerate(t["rings"]):
        defs.append(f'<linearGradient id="g{i}"><stop offset="0" stop-color="{lo}"/>'
                    f'<stop offset=".55" stop-color="{mid}"/><stop offset="1" stop-color="{hi}"/></linearGradient>'
                    f'<path id="p{i}" d="{petal(l, w)}" fill="url(#g{i})"/>')
        body += [f'<use href="#p{i}" transform="rotate({off + k * 45:g})"/>' for k in range(8)]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'preserveAspectRatio="xMidYMid slice"><defs>{"".join(defs)}</defs>'
           f'<path fill="url(#s)" d="M0 0h{W}v{H}H0z"/>'
           f'<g transform="translate({CX} {CY}) rotate(8)">{"".join(body)}</g></svg>\n')
    with open(os.path.join(OUT, f"wallpaper-{name}.svg"), "w", encoding="utf-8") as f:
        f.write(svg)
