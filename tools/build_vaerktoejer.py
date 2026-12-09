#!/usr/bin/env python3
"""Bygger Brygguidens tre værktøjer (90-dagesplanen, uge 2 og 5).

Læser vaerktoejer/<slug>.html, indsætter fælles CSS og data fra
data/products.json og skriver færdigt sideindhold til vaerktoejer/build/.
Indholdet lægges i WordPress som kladde (Custom HTML), aldrig direkte live.

Brug:
    python3 tools/build_vaerktoejer.py          # byg
    python3 tools/build_vaerktoejer.py --check  # byg og kontrollér
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "vaerktoejer"
OUT = SRC / "build"
SLUGS = ("udstyrs-finder", "kaffe-beregner", "abonnement-sammenligner")
# Hver side får kun den del af products.json, den bruger.
DATA_KEYS = {
    "udstyrs-finder": ("udstyr",),
    "kaffe-beregner": ("beregner_standard",),
    "abonnement-sammenligner": ("abonnementer",),
}


def build(slug: str, data: dict, css: str) -> str:
    html = (SRC / f"{slug}.html").read_text(encoding="utf-8")
    # Kun </ skal undslippes, så JSON ikke kan lukke <script>-tagget.
    data = {k: data[k] for k in DATA_KEYS[slug]}
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html.replace("/*BGV_CSS*/", css).replace("/*BGV_DATA*/", js)
    # WordPress' wpautop laver <p> og <br> af tomme linjer og linjeskift i
    # <script> og <style>; derfor fjernes tomme linjer i hele dokumentet.
    html = re.sub(r"<!-- slug:.*?-->\n", "", html)
    # WordPress-filtre (bl.a. linkbehandling) skriver <a>-tags om, også inde i
    # <script>. Tags i JavaScript-strenge skrives derfor som \x3c, som
    # browseren læser som < men filtrene ikke genkender som HTML.
    html = re.sub(
        r"<script>(.*?)</script>",
        lambda m: "<script>" + re.sub(r"<(/?[a-zA-Z])", r"\\x3c\1", m.group(1)) + "</script>",
        html,
        flags=re.S,
    )
    body = "\n".join(line for line in html.splitlines() if line.strip())
    # Én Custom HTML-blok: blokindhold køres ikke gennem wpautop.
    return "<!-- wp:html -->\n" + body + "\n<!-- /wp:html -->\n"


def check(slug: str, html: str, data: dict) -> list[str]:
    problems = []
    if "/*BGV_" in html:
        problems.append(f"{slug}: markør ikke erstattet")
    if re.search(r"\[\[|\{\{", html):
        problems.append(f"{slug}: pladsholder ([[ eller {{) i output")
    for script in re.findall(r"<script>(.*?)</script>", html, flags=re.S):
        if "<" in script:
            # wptexturize ødelægger && efter et < i scripts; brug > eller \x3c.
            problems.append(f"{slug}: < i <script> (brug > eller \\x3c)")
    if "<h1" in html:
        problems.append(f"{slug}: H1 hører til WordPress-titlen, ikke indholdet")
    for href in re.findall(r'href="(/[^"]*)"', html):
        if not href.endswith("/"):
            problems.append(f"{slug}: internt link uden afsluttende /: {href}")
    return problems


def main() -> int:
    data = json.loads((ROOT / "data" / "products.json").read_text(encoding="utf-8"))
    css = re.sub(r"/\*.*?\*/", "", (SRC / "faelles.css").read_text(encoding="utf-8"), flags=re.S).strip()
    problems = []
    for a in data["abonnementer"]:
        if a["affiliate"] and not a["url"].startswith("/go/"):
            problems.append(f"abonnement {a['id']}: affiliate-link skal gå via /go/")
    for k, u in data["udstyr"].items():
        if not (u["go"].startswith("/go/") and u["guide"].startswith("/")):
            problems.append(f"udstyr {k}: guide eller /go/-link mangler")
    OUT.mkdir(exist_ok=True)
    for slug in SLUGS:
        html = build(slug, data, css)
        problems += check(slug, html, data)
        (OUT / f"{slug}.html").write_text(html, encoding="utf-8")
        print(f"{slug}: {len(html):,} tegn")
    for p in problems:
        print("  FEJL:", p)
    print(f"{len(problems)} problem(er)")
    return 1 if problems and "--check" in sys.argv else 0


if __name__ == "__main__":
    sys.exit(main())
