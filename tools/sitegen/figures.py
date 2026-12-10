"""Illustrationsfigurer til siderne: emne → SVG-fil med dansk alt-tekst og billedtekst.

Hver side peger på et emne i `drafts/figures.json`; emnet slår op i `FIGURES`
herunder, som kender alt-tekst og billedtekst. Selve billedet genereres pr. slug
af `tools/make_figures.py` til `assets/img/<slug>.svg`.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MAPPING = ROOT / "drafts" / "figures.json"
IMAGE_DIR = ROOT / "assets" / "img"

FIGURES: dict[str, dict[str, str]] = {
    "kvaern": {
        "alt": "Illustration af en håndkværn med bønner i tragten og en skuffe til den formalede kaffe",
        "caption": "Figur: en håndkværn giver jævn formaling og fuld kontrol med indstillingen.",
    },
    "espresso": {
        "alt": "Illustration af en espressomaskine med portafilter og en kop under bryggegruppen",
        "caption": "Figur: espressomaskinen — dosis, tampning og tid er de tre knapper, du justerer med.",
    },
    "filter": {
        "alt": "Illustration af en pour-over-tragt over en kande ved siden af en tudekedel",
        "caption": "Figur: pour-over-tragt og kande — hældeteknik og bryggetid styrer ekstraktionen.",
    },
    "aeropress": {
        "alt": "Illustration af en AeroPress med stempel og filter over et krus",
        "caption": "Figur: AeroPress med stempel og filter — pres og tid former koppen.",
    },
    "stempelkande": {
        "alt": "Illustration af en stempelkande med stemplet halvt nede i kaffen",
        "caption": "Figur: stempelkanden — grov formaling og fire minutter giver en fyldig kop.",
    },
    "moka": {
        "alt": "Illustration af en moka-kande i to dele med tud og håndtag",
        "caption": "Figur: moka-kanden på komfuret — vand i bunden, kaffe i tragten, dampen presser op.",
    },
    "coldbrew": {
        "alt": "Illustration af en kande til cold brew med isterninger og filterpose",
        "caption": "Figur: cold brew trækker koldt i 12–18 timer og giver en sød, lav-syrlig kop.",
    },
    "bonner": {
        "alt": "Illustration af en pose kaffebønner og to bønner i nærbillede",
        "caption": "Figur: bønnerne og posen — friskhed, ristning og opbevaring afgør smagen.",
    },
    "vand": {
        "alt": "Illustration af en vanddråbe, en temperaturskala og et måleglas",
        "caption": "Figur: vand, temperatur og mineraler — grundlaget for hver eneste brygning.",
    },
    "maelk": {
        "alt": "Illustration af en mælkekande og en kop med dampet mælkeskum",
        "caption": "Figur: mælkekande og kop — dampning og mælkemængde afgør teksturen.",
    },
    "rengoring": {
        "alt": "Illustration af en rengøringsbørste og en flaske afkalkningsmiddel",
        "caption": "Figur: rengøring og afkalkning holder både smag og maskine i live.",
    },
    "udstyr": {
        "alt": "Illustration af en køkkenvægt, en elkedel og en tamper",
        "caption": "Figur: vægt, kedel og tamper — det udstyr der flytter mest ved resultatet.",
    },
    "sundhed": {
        "alt": "Illustration af et hjerte ved siden af en pulskurve",
        "caption": "Figur: kaffe og koffein — mængde og tidspunkt betyder mere end sorten.",
    },
    "oprindelse": {
        "alt": "Illustration af en globus med et markørmærke og bønner",
        "caption": "Figur: fra bønne til kop — oprindelse, forarbejdning og ristning følger kaffen.",
    },
    "smag": {
        "alt": "Illustration af en cupping-skål og et smagshjul i fire felter",
        "caption": "Figur: smagshjul og cupping — sødme, syre og bitterhed er de tre akser.",
    },
    "opsaetning": {
        "alt": "Illustration af et opsætningsvindue med kontakt og indstillingshjul",
        "caption": "Figur: opsætningen af konto, værktøj og forbindelser, trin for trin.",
    },
    "oversigt": {
        "alt": "Illustration af fire kort i et gitter med en liste ved siden af",
        "caption": "Figur: oversigten over sider og beslutninger i guiden.",
    },
    "redaktion": {
        "alt": "Illustration af to personer fra redaktionen ved siden af en kop kaffe",
        "caption": "Figur: redaktionen bag Brygguiden og de aftaler, vi arbejder efter.",
    },
    "test": {
        "alt": "Illustration af et forstørrelsesglas over en tjekliste",
        "caption": "Figur: sådan tester vi — samme metode, samme mål, hver gang.",
    },
}


def mapping() -> dict[str, str | dict[str, str]]:
    if not MAPPING.exists():
        return {}
    return json.loads(MAPPING.read_text(encoding="utf-8"))


def for_slug(slug: str) -> dict[str, str] | None:
    """Returnerer figur, alt-tekst og billedtekst til en slug (eller None)."""
    entry = mapping().get(slug)
    if isinstance(entry, dict):
        motif = entry.get("motif", "")
        if not motif or motif not in FIGURES:
            return None
        fallback = FIGURES[motif]
        return {
            "motif": motif,
            "file": f"assets/img/{slug}.svg",
            "alt": entry.get("alt") or fallback["alt"],
            "caption": entry.get("caption") or fallback["caption"],
        }
    motif = entry
    if not motif or motif not in FIGURES:
        return None
    meta = FIGURES[motif]
    return {
        "motif": motif,
        "file": f"assets/img/{slug}.svg",
        "alt": meta["alt"],
        "caption": meta["caption"],
    }


def missing_files() -> list[str]:
    """Figurfiler der mangler i assets/img/ for de slugs, der bruges."""
    return sorted(
        {f"assets/img/{slug}.svg" for slug in mapping() if not (IMAGE_DIR / f"{slug}.svg").exists()}
    )
