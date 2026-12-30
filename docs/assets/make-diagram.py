#!/usr/bin/env python3
"""Draws architecture-light.svg and architecture-dark.svg.

One drawing and two palettes, because GitHub shows the README in both themes.
The logos are from Simple Icons (CC0).
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
THEMES = {
    "light": dict(bg="#ffffff", ink="#1f2328", soft="#59636e", card="#ffffff", line="#d1d9e0", zone="#f6f8fa",
                  ok="#1a7f37", no="#cf222e", accent="#7b42bc", warm="#bc4c00", k8s="#326ce5", k8szone="#eef4ff"),
    "dark": dict(bg="#0d1117", ink="#f0f6fc", soft="#9198a1", card="#151b23", line="#3d444d", zone="#10151c",
                 ok="#4ac26b", no="#ff7b72", accent="#b48aef", warm="#f0a35e", k8s="#79a7ff", k8szone="#111a2b"),
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def draw(c):
    out = []

    def text(x, y, words, size=13, color="ink", weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{c[color]}" '
                   f'text-anchor="{anchor}">{words}</text>')

    def rect(x, y, w, h, fill="card", stroke="line", dash="", radius=10, width=1.2):
        dashes = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{c[fill]}" '
                   f'stroke="{c[stroke]}" stroke-width="{width}"{dashes}/>')

    def icon(name, x, y, size, color):
        path = re.search(r'<path d="([^"]+)"', (HERE / "icons" / f"{name}.svg").read_text()).group(1)
        out.append(f'<path transform="translate({x} {y}) scale({size / 24})" fill="{c[color]}" d="{path}"/>')

    def card(x, y, w, h, title, detail, logo=None, color="ink"):
        rect(x, y, w, h)
        left = x + 14
        if logo:
            icon(logo, x + 14, y + h / 2 - 11, 22, color)
            left = x + 48
        lines = detail if isinstance(detail, list) else [detail]
        top = y + h / 2 - 8 * len(lines) + 4
        text(left, top, title, 14, weight=600)
        for i, line in enumerate(lines):
            text(left, top + 18 + 16 * i, line, 12, "soft")

    def arrow(points, color, label=None, at=None, anchor="middle", dash=""):
        path = "M" + " L".join(f"{x} {y}" for x, y in points)
        dashes = f' stroke-dasharray="{dash}"' if dash else ""
        out.append(f'<path d="{path}" fill="none" stroke="{c[color]}" stroke-width="2"{dashes} '
                   f'marker-end="url(#{color})"/>')
        if label:
            text(*at, label, 12, color, 600, anchor)

    # Build
    text(24, 40, "BUILD", 11, "soft", 700)
    rect(24, 52, 300, 372, "zone")
    icon("github", 42, 68, 20, "ink")
    text(72, 83, "GitHub Actions", 14, weight=600)
    card(44, 108, 260, 72, "The workflow of a service", ["asks for a build, cannot change", "how it is made"])
    card(44, 220, 260, 72, "The trusted builder", ["build-sign.yml, reusable:", "it signs, not the service"])
    card(44, 332, 260, 72, "Image and provenance", ["which workflow built which digest,", "in a public log"])
    arrow([(174, 180), (174, 212)], "accent")
    arrow([(174, 292), (174, 324)], "accent")

    # Admission
    rect(380, 52, 440, 372, "k8szone", "k8s", "", 12, 1.6)
    icon("kubernetes", 396, 64, 22, "k8s")
    text(428, 81, "Kubernetes", 14, "k8s", 700)
    card(400, 108, 180, 72, "WebApp or Pod", ["wants to run", "an image"])
    card(620, 108, 180, 72, "BuildIdentity", ["the expected workflow,", "written by the platform"])
    rect(460, 246, 280, 100, "card", "k8s", "", 10, 1.6)
    text(600, 280, "provenance-gate", 16, weight=700, anchor="middle")
    text(600, 304, "is this the build that belongs", 12, "soft", anchor="middle")
    text(600, 320, "to this service?", 12, "soft", anchor="middle")
    arrow([(490, 180), (490, 238)], "k8s", "asks", (480, 214), "end")
    arrow([(710, 180), (710, 238)], "warm", "expected", (720, 214), "start")
    arrow([(304, 368), (600, 368), (600, 354)], "accent", "signed provenance", (516, 388))

    # Outcomes
    text(876, 40, "ANSWER", 11, "soft", 700)
    rows = [("Its own workflow", "genuine signature", "admitted", "ok"),
            ("No provenance at all", "no signature", "refused", "no"),
            ("Another workflow", "same builder, genuine signature", "refused", "no")]
    for i, (title, detail, answer, color) in enumerate(rows):
        y = 108 + i * 112
        card(876, y, 300, 72, title, [detail])
        text(1160, y + 41, answer, 13, color, 700, "end")
        arrow([(740, 296), (848, 296), (848, y + 36), (868, y + 36)], color)

    markers = "".join(
        f'<marker id="{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
        f'<path d="M0 0L10 5L0 10z" fill="{c[k]}"/></marker>' for k in ("accent", "ok", "no", "warm", "k8s"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 448" font-family="{FONT}">'
            f'<defs>{markers}</defs><rect width="1200" height="448" fill="{c["bg"]}"/>' + "".join(out) + "</svg>\n")


for theme, colors in THEMES.items():
    (HERE / f"architecture-{theme}.svg").write_text(draw(colors))
