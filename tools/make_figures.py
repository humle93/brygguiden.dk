"""Genererer én SVG-figur pr. artikel ud fra emnet i `drafts/figures.json`.

Hver artikel får sin egen fil i `assets/img/<slug>.svg`: grundmotivet kommer fra
emnet, mens accentfarve og detaljesymbol vælges ud fra artiklens egne nøgleord, så
to artikler aldrig deler billede. Kør scriptet efter en ændring i figures.json:

    python3 tools/make_figures.py
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAPPING = ROOT / "drafts" / "figures.json"
OUT = ROOT / "assets" / "img"

HEAD = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" width="960" height="540" role="img">\n'
    "<title>{title}</title>\n"
    '<rect width="960" height="540" fill="{bg}"/>\n'
    '<rect x="48" y="36" width="864" height="468" rx="26" fill="#fffaf5" stroke="#e6d7c7" stroke-width="3"/>\n'
)
GROUP = '<g stroke="#2b1d16" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" fill="none">\n{body}\n</g>\n'

# Grundmotiv pr. emne. %(a)s er emnets accentfarve, %(l)s den lyse variant.
MOTIFS: dict[str, str] = {
    "kvaern": '<path d="M400 110h160l-40 92h-80z" fill="%(l)s"/><rect x="420" y="202" width="120" height="180" rx="18" fill="%(a)s"/><rect x="432" y="382" width="96" height="38" rx="8" fill="%(l)s"/><path d="M480 202v-52h70"/><circle cx="560" cy="150" r="16" fill="%(a)s"/><circle cx="455" cy="140" r="7" fill="#2b1d16" stroke="none"/><circle cx="500" cy="130" r="7" fill="#2b1d16" stroke="none"/><circle cx="530" cy="152" r="7" fill="#2b1d16" stroke="none"/>',
    "espresso": '<rect x="320" y="130" width="320" height="220" rx="20" fill="#2b1d16"/><rect x="352" y="160" width="120" height="70" rx="8" fill="%(l)s" stroke="none"/><circle cx="560" cy="180" r="18" fill="%(a)s" stroke="none"/><rect x="430" y="350" width="100" height="26" rx="6" fill="%(a)s"/><path d="M530 366h90"/><path d="M400 430h150l-16 46h-118z" fill="#fffaf5"/><path d="M440 400c0-20 20-20 20-42" stroke="%(a)s"/>',
    "filter": '<path d="M330 150h180l-90 112z" fill="%(l)s"/><path d="M420 262v58"/><path d="M300 360h240v90a20 20 0 0 1-20 20h-200a20 20 0 0 1-20-20z" fill="#fffaf5"/><rect x="580" y="200" width="120" height="120" rx="18" fill="%(a)s"/><path d="M580 240l-74-42"/><path d="M640 320v42"/>',
    "aeropress": '<rect x="400" y="150" width="120" height="190" rx="14" fill="%(l)s"/><rect x="430" y="96" width="60" height="54" rx="8" fill="%(a)s"/><path d="M460 96V62"/><path d="M400 340h120l-14 42h-92z" fill="%(a)s"/><path d="M368 428h184l-18 50h-148z" fill="#fffaf5"/>',
    "stempelkande": '<path d="M390 180h150v200a30 30 0 0 1-30 30h-90a30 30 0 0 1-30-30z" fill="#fffaf5"/><path d="M465 120v120"/><rect x="450" y="104" width="30" height="18" rx="6" fill="%(a)s"/><path d="M428 246h76" stroke="%(a)s"/><path d="M540 300c32 0 32 62 0 62"/><path d="M406 356h112" stroke="%(a)s"/>',
    "moka": '<path d="M400 302h160l-20 92h-120z" fill="%(l)s"/><path d="M400 302l30-112h100l30 112" fill="%(a)s"/><path d="M560 210l52-32"/><path d="M640 240c32 20 32 62 0 82"/><path d="M440 394h80"/>',
    "coldbrew": '<path d="M370 170h180l-14 240a24 24 0 0 1-24 22h-104a24 24 0 0 1-24-22z" fill="%(l)s"/><rect x="390" y="228" width="52" height="52" fill="#8fb3c7"/><rect x="452" y="300" width="46" height="46" fill="#8fb3c7"/><path d="M370 250h180" stroke="%(a)s"/><path d="M560 200l42-42"/>',
    "bonner": '<path d="M330 250h200l-20 172a20 20 0 0 1-20 18h-120a20 20 0 0 1-20-18z" fill="%(l)s"/><path d="M330 250l20-42h160l20 42"/><ellipse cx="620" cy="300" rx="42" ry="30" fill="%(a)s"/><path d="M578 300c20-14 62-14 84 0"/><ellipse cx="704" cy="382" rx="36" ry="26" fill="%(a)s"/><path d="M668 382c18-10 54-10 72 0"/>',
    "vand": '<path d="M480 116c60 82 90 112 90 162a90 90 0 0 1-180 0c0-50 30-80 90-162z" fill="#8fb3c7"/><path d="M300 430h360"/><path d="M330 430v-40"/><path d="M420 430v-62"/><path d="M510 430v-40"/><path d="M600 430v-72"/><circle cx="712" cy="214" r="34" fill="#fffaf5"/><path d="M712 214v-20"/>',
    "maelk": '<path d="M336 232h120v140a30 30 0 0 1-30 30h-60a30 30 0 0 1-30-30z" fill="#fffaf5"/><path d="M456 254l42-32v152"/><path d="M372 300c22-16 48-16 70 0" stroke="%(a)s"/><path d="M556 330h180v52a30 30 0 0 1-30 30h-120a30 30 0 0 1-30-30z" fill="%(l)s"/><path d="M736 342c42 0 42 62 0 62"/><path d="M620 296c20-28 44 8 64-10c-6 26-22 36-32 36s-26-8-32-26z" fill="%(a)s"/>',
    "rengoring": '<path d="M384 168l44 22-46 128-44-22z" fill="%(a)s"/><path d="M338 296l-16 58"/><path d="M366 306l-16 56"/><rect x="524" y="236" width="120" height="204" rx="16" fill="#8fb3c7"/><rect x="562" y="196" width="44" height="42" rx="6" fill="%(l)s"/><path d="M700 214l28-28"/><path d="M764 276l28-28"/><path d="M690 330l24-24"/>',
    "udstyr": '<rect x="326" y="330" width="224" height="82" rx="14" fill="%(l)s"/><rect x="360" y="302" width="94" height="30" rx="6" fill="%(a)s"/><path d="M610 302h116a20 20 0 0 1 20 20v90h-156v-90a20 20 0 0 1 20-20z" fill="%(a)s"/><path d="M610 322l-52-42"/><path d="M672 302v-42a20 20 0 0 1 40 0"/>',
    "sundhed": '<path d="M470 300c-38-48-106-38-106 20 0 48 68 86 106 116 38-30 106-68 106-116 0-58-68-68-106-20z" fill="#c05a4a"/><path d="M300 410h96l18-40 26 78 20-38h180"/>',
    "oprindelse": '<circle cx="470" cy="276" r="148" fill="%(l)s"/><path d="M322 276h296"/><path d="M470 128v296"/><path d="M360 196c62 44 158 44 220 0"/><path d="M360 356c62-44 158-44 220 0"/><path d="M628 150v84l-34-12z" fill="%(a)s"/><circle cx="628" cy="146" r="16" fill="%(a)s"/>',
    "smag": '<path d="M330 262h200v28a100 42 0 0 1-200 0z" fill="#fffaf5"/><path d="M530 282c44 0 44 54 0 54"/><path d="M382 250c10-30-8-30 2-58" stroke="%(a)s"/><path d="M432 250c10-30-8-30 2-58" stroke="%(a)s"/><path d="M482 250c10-30-8-30 2-58" stroke="%(a)s"/><circle cx="700" cy="300" r="86" fill="%(l)s"/><path d="M700 214v172"/><path d="M614 300h172"/><path d="M640 240l120 120"/><path d="M760 240L640 360"/>',
    "opsaetning": '<rect x="356" y="168" width="248" height="164" rx="16" fill="%(l)s"/><path d="M440 332v42h80v-42"/><path d="M416 374h176"/><circle cx="480" cy="250" r="34" fill="%(a)s"/><path d="M480 216v-48"/><path d="M604 200l42-22"/>',
    "oversigt": '<rect x="316" y="146" width="146" height="104" rx="10" fill="%(l)s"/><rect x="496" y="146" width="146" height="104" rx="10" fill="%(l)s"/><rect x="316" y="286" width="146" height="104" rx="10" fill="%(l)s"/><rect x="496" y="286" width="146" height="104" rx="10" fill="%(a)s"/><path d="M690 190h120"/><path d="M690 258h96"/><path d="M690 326h120"/>',
    "redaktion": '<circle cx="398" cy="216" r="46" fill="%(l)s"/><path d="M318 382c0-52 40-84 80-84s80 32 80 84" fill="%(l)s"/><circle cx="540" cy="240" r="38" fill="%(l)s"/><path d="M472 402c0-42 32-68 68-68s68 26 68 68" fill="%(l)s"/><path d="M648 330h86v18a30 30 0 0 1-30 30h-26"/><path d="M734 340c24 0 24 34 0 34"/>',
    "test": '<circle cx="446" cy="244" r="92" fill="#fffaf5"/><path d="M514 310l68 68"/><path d="M406 238l26 26 46-52" stroke="%(a)s"/><path d="M620 200h140"/><path d="M620 262h106"/><path d="M620 324h140"/>',
}

# Emnets grundfarve; artiklen får en variation inden for samme familie.
BASE = {
    "kvaern": "#b5651d", "espresso": "#8c4a21", "filter": "#b5651d", "aeropress": "#a8582b",
    "stempelkande": "#9c5a2c", "moka": "#8f4d22", "coldbrew": "#4f7f93", "bonner": "#8a5a2b",
    "vand": "#5f8fa8", "maelk": "#c08a5e", "rengoring": "#6f8f7a", "udstyr": "#8d6a3f",
    "sundhed": "#b3554a", "oprindelse": "#8a6a3a", "smag": "#a3682f", "opsaetning": "#6b6f8a",
    "oversigt": "#7a6a5a", "redaktion": "#8a6a52", "test": "#6b7f5e",
}

# Detaljesymbol nederst til højre: artiklens eget kendetegn.
GLYPHS = {
    "tid": '<circle cx="812" cy="410" r="42" fill="#fffaf5"/><path d="M812 382v30l20 14"/>',
    "varme": '<path d="M812 372c22 30 34 42 34 60a34 34 0 0 1-68 0c0-18 12-30 34-60z" fill="%(a)s"/>',
    "vaegt": '<rect x="770" y="392" width="84" height="52" rx="8" fill="%(l)s"/><path d="M812 392v-26l-18-10"/>',
    "boenne": '<ellipse cx="812" cy="404" rx="38" ry="28" fill="%(a)s"/><path d="M776 404c18-12 54-12 72 0"/>',
    "draabe": '<path d="M812 368c26 34 38 46 38 64a38 38 0 0 1-76 0c0-18 12-30 38-64z" fill="#8fb3c7"/>',
    "blad": '<path d="M780 432c0-40 28-64 64-64c0 40-26 64-64 64z" fill="#6b7f5e"/><path d="M780 432l52-46"/>',
    "gnist": '<path d="M812 368l14 34 34 14-34 14-14 34-14-34-34-14 34-14z" fill="%(a)s"/>',
    "boble": '<circle cx="792" cy="392" r="16" fill="#8fb3c7"/><circle cx="828" cy="416" r="12" fill="#8fb3c7"/><circle cx="800" cy="434" r="9" fill="#8fb3c7"/>',
}

KEYWORDS = (
    ("tid", r"tid|minut|sekund|tempo|bryggetid|vent"),
    ("varme", r"temperatur|varm|kog|rist|steam|damp"),
    ("vaegt", r"vaegt|vægt|dosis|forhold|ratio|gram|ml"),
    ("draabe", r"vand|filter|kalk|mineral|haardhed|hårdhed|bloed|blød"),
    ("blad", r"have|grums|plante|kompost|baeredygtig|bæredygtig"),
    ("boble", r"rens|afkalk|rengor|rengør|service|backflush"),
    ("gnist", r"strom|strøm|el|maskine|automat|program"),
    ("boenne", r"boenne|bønne|rist|arabica|robusta|oprindelse|single|blend|kapsel|abonnement|opbevar|fryser"),
)


def accent(base: str, slug: str) -> tuple[str, str]:
    """Flytter grundfarven en smule pr. slug, så to artikler ikke får samme tone.

    Forskydningen læses som et trecifret tal fra slugens navn, så hver slug får sin
    egen kombination af rød-, grøn- og blåforskydning — også når to artikler har
    samme emne.
    """
    r, g, b = (int(base[i : i + 2], 16) for i in (1, 3, 5))
    value = sum(ord(c) * (i + 7) for i, c in enumerate(slug))
    dr, dg, db = value % 13 - 6, value // 13 % 11 - 5, value // 143 % 9 - 4
    r = max(24, min(220, r + dr * 5))
    g = max(24, min(200, g + dg * 5))
    b = max(24, min(200, b + db * 5))
    light = tuple(min(250, int(c + (250 - c) * 0.72)) for c in (r, g, b))
    return f"#{r:02x}{g:02x}{b:02x}", f"#{light[0]:02x}{light[1]:02x}{light[2]:02x}"


def glyph(slug: str, a: str, l: str) -> str:
    text = slug.replace("-", " ")
    for name, pattern in KEYWORDS:
        if re.search(pattern, text):
            return GLYPHS[name] % {"a": a, "l": l}
    return GLYPHS["boenne"] % {"a": a, "l": l}


def render(slug: str, motif: str, title: str | None = None) -> str:
    a, l = accent(BASE[motif], slug)
    body = (MOTIFS[motif] % {"a": a, "l": l}) + "\n" + glyph(slug, a, l)
    bg = "#f7f1ea" if sum(slug.encode()) % 2 == 0 else "#f6f0e8"
    label = html.escape(title or slug.replace("-", " ").capitalize())
    return HEAD.format(bg=bg, title=label) + GROUP.format(body=body) + "</svg>\n"


def main() -> int:
    mapping = json.loads(MAPPING.read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, entry in sorted(mapping.items()):
        if isinstance(entry, dict):
            motif = entry.get("motif", "")
            title = entry.get("alt") or entry.get("caption")
        else:
            motif = entry
            title = None
        if motif not in MOTIFS:
            raise SystemExit(f"{slug}: ukendt emne »{motif}«")
        (OUT / f"{slug}.svg").write_text(render(slug, motif, title=title), encoding="utf-8")
    print(f"{len(mapping)} figurer skrevet til {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
