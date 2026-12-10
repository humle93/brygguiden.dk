#!/usr/bin/env python3
"""Genererer Open Graph-billeder (.webp, 1200x630) til Brygguiden med Pillow.

Bygger både standardbilledet `assets/brygguiden-og.webp` og pr-side billeder
`site/assets/og/<slug>.webp` under det statiske byg.

    python3 tools/make_og_images.py            # generer default OG-billede i assets/
"""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterable

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from make_figures import BASE, accent  # noqa: E402

WIDTH = 1200
HEIGHT = 630
DEFAULT_OG = ROOT / "assets" / "brygguiden-og.webp"

SERIF_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSerif.ttf",
)
SANS_BOLD_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
)
SANS_CANDIDATES = (
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
)


def _load_font(candidates: Iterable[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for path in candidates:
        if Path(path).is_file():
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def _wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.ImageFont, max_width: int, max_lines: int) -> list[str]:
    words = text.split()
    if not words:
        return []
    lines: list[str] = []
    current = words[0]
    for word in words[1:]:
        candidate = f"{current} {word}"
        bbox = draw.textbbox((0, 0), candidate, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current = candidate
        else:
            lines.append(current)
            current = word
            if len(lines) == max_lines - 1:
                break
    used_words = sum(len(line.split()) for line in lines)
    rest = " ".join(words[used_words:])
    if rest:
        if len(lines) == max_lines - 1:
            while rest and draw.textbbox((0, 0), rest + "…", font=font)[2] > max_width and " " in rest:
                rest = rest.rsplit(" ", 1)[0]
            if draw.textbbox((0, 0), rest, font=font)[2] > max_width:
                while len(rest) > 3 and draw.textbbox((0, 0), rest + "…", font=font)[2] > max_width:
                    rest = rest[:-1]
                rest += "…"
        lines.append(rest)
    return lines[:max_lines]


def render_og_image(
    *,
    title: str,
    subtitle: str,
    slug: str,
    motif: str,
    out_path: Path,
) -> Path:
    base_color = BASE.get(motif, "#b5651d")
    acc_color, light_color = accent(base_color, slug)

    img = Image.new("RGB", (WIDTH, HEIGHT), "#f7f1ea")
    draw = ImageDraw.Draw(img)

    # Ydre ramme og varmt kort
    draw.rounded_rectangle([(36, 36), (WIDTH - 36, HEIGHT - 36)], radius=28, fill="#fffaf5", outline="#e6d7c7", width=3)

    # Accentbjælke til venstre og dekorative cirkler til højre
    draw.rounded_rectangle([(36, 36), (58, HEIGHT - 36)], radius=12, fill=acc_color)
    draw.ellipse([(WIDTH - 290, 90), (WIDTH - 70, 310)], fill=light_color, outline="#e6d7c7", width=3)
    draw.ellipse([(WIDTH - 220, 160), (WIDTH - 140, 240)], fill=acc_color)

    # Kaffebønne-detalje nederst til højre
    draw.ellipse([(WIDTH - 230, HEIGHT - 200), (WIDTH - 106, HEIGHT - 110)], fill=acc_color, outline="#2b1d16", width=4)
    draw.arc([(WIDTH - 210, HEIGHT - 170), (WIDTH - 126, HEIGHT - 132)], start=190, end=350, fill="#fffaf5", width=4)

    badge_font = _load_font(SANS_BOLD_CANDIDATES, 24)
    title_font = _load_font(SERIF_CANDIDATES, 54)
    sub_font = _load_font(SANS_CANDIDATES, 27)
    foot_font = _load_font(SANS_BOLD_CANDIDATES, 22)

    draw.text((100, 92), "BRYGGUIDEN.DK", font=badge_font, fill=acc_color)

    title_lines = _wrap_text(draw, title, title_font, max_width=760, max_lines=3)
    y = 152
    for line in title_lines:
        draw.text((100, y), line, font=title_font, fill="#231c18")
        y += 68

    sub_lines = _wrap_text(draw, subtitle, sub_font, max_width=780, max_lines=2)
    y = max(y + 22, 388)
    for line in sub_lines:
        draw.text((100, y), line, font=sub_font, fill="#6b5d54")
        y += 38

    draw.line([(100, HEIGHT - 112), (WIDTH - 320, HEIGHT - 112)], fill="#e6dfd5", width=2)
    draw.text((100, HEIGHT - 92), "Danske guides om kaffe, udstyr og brygning derhjemme", font=foot_font, fill="#6b5d54")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(out_path, format="WEBP", quality=86, method=6)
    return out_path


def ensure_default_og(out_path: Path = DEFAULT_OG) -> Path:
    return render_og_image(
        title="Brygguiden — danske guides om kaffe, udstyr og brygning",
        subtitle="Brygmetoder, kværne, espressomaskiner, bønner, mælkekaffe og fejlfinding derhjemme.",
        slug="brygguiden-forside",
        motif="oversigt",
        out_path=out_path,
    )


def main() -> int:
    path = ensure_default_og()
    print(f"Standard OG-billede skrevet til {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
