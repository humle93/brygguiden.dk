"""Tests for de tre interaktive Brygguiden-værktøjer i drafts/nye-sider/.

Kør uden WordPress:
    python3 -m unittest discover -s tools/tests -v
"""

from __future__ import annotations

import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import brygguiden_faq_schema as faq_tool  # noqa: E402
import build_site  # noqa: E402
from sitegen import pages as site_pages  # noqa: E402

TOOL_SLUGS = (
    "udstyrs-finder",
    "kaffe-beregner",
    "kaffeabonnement-sammenligner",
)

REQUIRED_LINKS = {
    "udstyrs-finder": (
        "/espressomaskine/",
        "/kaffekvaern/",
        "/pour-over/",
        "/stempelkande/",
        "/aeropress/",
    ),
    "kaffe-beregner": (
        "/kaffevaegt/",
        "/hvor-meget-kaffe-pr-kop/",
        "/kaffekvaern/",
        "/espressomaskine/",
    ),
    "kaffeabonnement-sammenligner": (
        "/kaffeabonnement/",
        "/kaffeboenner-opbevaring/",
        "/kaffekvaern/",
        "/kaffe-beregner/",
    ),
}


class ControlParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.forms = 0
        self.in_form = 0
        self.selects: list[dict[str, str]] = []
        self.inputs: list[dict[str, str]] = []
        self.buttons: list[dict[str, str]] = []
        self.labels_for: list[str] = []
        self.fieldsets_without_legend = 0
        self._fieldset_stack: list[bool] = []
        self.live_regions = 0
        self.inline_events: list[str] = []
        self.external_resources: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        for key in attr_map:
            if key.startswith("on"):
                self.inline_events.append(f"<{tag} {key}=...>")
        if tag == "script" and attr_map.get("src", "").startswith(("http://", "https://")):
            self.external_resources.append(attr_map["src"])
        if tag == "link" and attr_map.get("href", "").startswith(("http://", "https://")):
            self.external_resources.append(attr_map["href"])
        if tag == "form":
            self.forms += 1
            self.in_form += 1
        elif tag == "fieldset":
            self._fieldset_stack.append(False)
        elif tag == "legend" and self._fieldset_stack:
            self._fieldset_stack[-1] = True
        elif tag == "select":
            self.selects.append({"id": attr_map.get("id", ""), "in_form": str(self.in_form > 0)})
        elif tag == "input":
            self.inputs.append(
                {
                    "id": attr_map.get("id", ""),
                    "type": attr_map.get("type", "text"),
                    "in_form": str(self.in_form > 0),
                }
            )
        elif tag == "button":
            self.buttons.append({"type": attr_map.get("type", ""), "in_form": str(self.in_form > 0)})
        elif tag == "label" and "for" in attr_map:
            self.labels_for.append(attr_map["for"])
        if attr_map.get("aria-live"):
            self.live_regions += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "form" and self.in_form > 0:
            self.in_form -= 1
        elif tag == "fieldset" and self._fieldset_stack:
            if not self._fieldset_stack.pop():
                self.fieldsets_without_legend += 1


class InteractiveToolsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pages = site_pages.load_pages(verbose=False)
        cls.by_slug = {page.slug: page for page in cls.pages}

    def test_tool_pages_present_and_meet_word_and_eeat_rules(self) -> None:
        for slug in TOOL_SLUGS:
            self.assertIn(slug, self.by_slug)
            page = self.by_slug[slug]
            raw = (ROOT / page.source).read_text(encoding="utf-8")
            self.assertGreaterEqual(page.words, 800, f"{slug}: under 800 ord ({page.words})")
            self.assertGreaterEqual(page.words, 900, f"{slug}: under 900 ord ({page.words})")
            self.assertLessEqual(page.words, 1150, f"{slug}: over 1150 ord ({page.words})")
            self.assertGreaterEqual(len(page.description), 50)
            self.assertLessEqual(len(page.description), 155)
            self.assertIn("Brygguiden Redaktionen", raw)
            self.assertIn("Opdateret:", raw)
            self.assertNotIn("Humle91", raw)
            self.assertNotIn("Kaffeguiden", raw)
            self.assertNotRegex(page.body, r"\[(?!\s*\.\.\.)[A-Za-zæøåÆØÅ ]{3,}\]|\{\{|ca-pub-X")

    def test_tool_pages_have_accessible_interactive_controls(self) -> None:
        for slug in TOOL_SLUGS:
            page = self.by_slug[slug]
            parser = ControlParser()
            parser.feed(page.body)
            self.assertGreaterEqual(parser.forms, 1, f"{slug}: mangler <form>")
            self.assertGreaterEqual(len(parser.selects), 1, f"{slug}: mangler <select>")
            self.assertGreaterEqual(len(parser.inputs), 1, f"{slug}: mangler <input>")
            self.assertTrue(
                any(btn["type"] == "submit" and btn["in_form"] == "True" for btn in parser.buttons),
                f"{slug}: mangler <button type='submit'> i <form>",
            )
            self.assertEqual(parser.fieldsets_without_legend, 0, f"{slug}: <fieldset> uden <legend>")
            self.assertGreaterEqual(parser.live_regions, 1, f"{slug}: mangler aria-live resultatfelt")
            self.assertEqual(parser.inline_events, [], f"{slug}: inline event handlers fundet")
            self.assertEqual(parser.external_resources, [], f"{slug}: eksterne CDN-kald fundet")

            label_set = set(parser.labels_for)
            for control in parser.selects + parser.inputs:
                self.assertEqual(control["in_form"], "True", f"{slug}: kontrol uden for <form>")
                self.assertTrue(control["id"], f"{slug}: kontrol mangler id")
                self.assertIn(control["id"], label_set, f"{slug}: mangler <label for='{control['id']}'>")

            scripts = re.findall(r"<script>(.*?)</script>", page.body, re.S)
            self.assertGreaterEqual(len(scripts), 1, f"{slug}: mangler inline <script>")
            for idx, script in enumerate(scripts):
                self.assertNotIn("\n\n", script, f"{slug} script #{idx} har blanke linjer (wpautop-risiko)")

    def test_tool_pages_have_valid_faq_schema(self) -> None:
        for slug in TOOL_SLUGS:
            raw = (ROOT / self.by_slug[slug].source).read_text(encoding="utf-8")
            pairs = faq_tool.extract_faq(raw)
            self.assertGreaterEqual(len(pairs), 3, f"{slug}: for få FAQ-par")
            match = re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S)
            self.assertIsNotNone(match, f"{slug}: mangler FAQPage JSON-LD")
            data = json.loads(match.group(1))
            self.assertEqual(data.get("@type"), "FAQPage")
            self.assertEqual(len(data.get("mainEntity", [])), len(pairs))

    def test_tool_pages_internal_links_and_not_orphans(self) -> None:
        for slug, expected in REQUIRED_LINKS.items():
            body = self.by_slug[slug].body
            for target in expected:
                self.assertIn(f'href="{target}"', body, f"{slug}: mangler link til {target}")
            self.assertIn("<table", body, f"{slug}: mangler sammenligningstabel")
            self.assertIn("Fejlfinding", body, f"{slug}: mangler fejlfindingssektion")

        oversigt_body = self.by_slug["guides-oversigt"].body
        for slug in TOOL_SLUGS:
            self.assertIn(f'href="/{slug}/"', oversigt_body, f"guides-oversigt linker ikke til /{slug}/")

    def test_tool_pages_build_cleanly_with_figures_and_og_images(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            pages = build_site.build(out)
            problems = build_site.check(out, pages)
            self.assertEqual(problems, [], f"build_site.check fandt fejl: {problems}")

            for slug in TOOL_SLUGS:
                html_path = out / slug / "index.html"
                self.assertTrue(html_path.exists(), f"{slug}/index.html mangler")
                self.assertTrue((out / "assets" / "img" / f"{slug}.svg").exists())
                self.assertTrue((out / "assets" / "og" / f"{slug}.webp").exists())
                html_text = html_path.read_text(encoding="utf-8")
                self.assertIn('<html lang="da-DK">', html_text)
                self.assertIn("Brygguiden Redaktionen", html_text)
                self.assertIn("Opdateret:", html_text)
                ld_blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html_text, re.S)
                types = [json.loads(block).get("@type") for block in ld_blocks]
                self.assertEqual(sorted(types), ["Article", "BreadcrumbList", "FAQPage"])

    def test_tool_javascript_syntax_and_behavior_with_node(self) -> None:
        node = shutil.which("node")
        if not node:
            raise unittest.SkipTest("node ikke tilgængelig")

        harness = r"""
const fs = require("fs");
const vm = require("vm");
const payload = JSON.parse(fs.readFileSync(0, "utf8"));

function makeEl(id, tag, opts) {
  const attrs = Object.assign({}, (opts && opts.attrs) || {});
  const listeners = {};
  const el = {
    id,
    tagName: tag.toUpperCase(),
    value: (opts && opts.value) || "",
    checked: Boolean(opts && opts.checked),
    hidden: Boolean(opts && opts.hidden),
    textContent: "",
    children: [],
    listeners,
    addEventListener(ev, fn) {
      listeners[ev] = listeners[ev] || [];
      listeners[ev].push(fn);
    },
    dispatch(ev, extra) {
      const event = Object.assign({ type: ev, preventDefault() {} }, extra || {});
      (listeners[ev] || []).forEach((fn) => fn(event));
    },
    setAttribute(k, v) { attrs[k] = String(v); },
    getAttribute(k) { return Object.prototype.hasOwnProperty.call(attrs, k) ? attrs[k] : null; },
    removeAttribute(k) { delete attrs[k]; },
    appendChild(child) { el.children.push(child); return child; },
    removeChild(child) {
      const idx = el.children.indexOf(child);
      if (idx !== -1) el.children.splice(idx, 1);
    },
    get firstChild() { return el.children[0] || null; },
    focus() { el.focused = true; },
    querySelector(sel) { return (opts && opts.querySelector && opts.querySelector(sel)) || null; },
  };
  return el;
}

function runScript(code, elements, selectorAll) {
  const sandbox = {
    Number,
    Math,
    Map,
    Array,
    Boolean,
    String,
    Object,
    window: { setTimeout: (fn) => fn() },
    document: {
      getElementById(id) { return elements[id] || null; },
      querySelectorAll(sel) { return selectorAll ? selectorAll(sel) : []; },
      createElement(tag) { return makeEl("", tag); },
    },
  };
  vm.runInNewContext(code, sandbox);
}

// 1. udstyrs-finder
{
  let smagVal = "filter";
  const elems = {
    "uf-form": makeEl("uf-form", "form", {
      querySelector(sel) {
        if (sel.indexOf('name="smag"') !== -1) return { value: smagVal };
        return null;
      },
    }),
    "uf-kopper": makeEl("uf-kopper", "input", { value: "2" }),
    "uf-kopper-err": makeEl("uf-kopper-err", "p", { hidden: true }),
    "uf-budget": makeEl("uf-budget", "select", { value: "1000-2500" }),
    "uf-tid": makeEl("uf-tid", "select", { value: "mellem" }),
    "uf-maelk": makeEl("uf-maelk", "input", { checked: false }),
    "uf-res-title": makeEl("uf-res-title", "h3"),
    "uf-res-summary": makeEl("uf-res-summary", "p"),
    "uf-res-metode": makeEl("uf-res-metode", "span"),
    "uf-res-kvaern": makeEl("uf-res-kvaern", "span"),
    "uf-res-pris": makeEl("uf-res-pris", "span"),
    "uf-res-tid": makeEl("uf-res-tid", "span"),
    "uf-res-note": makeEl("uf-res-note", "p"),
    "uf-res-links": makeEl("uf-res-links", "ul"),
  };
  runScript(payload["udstyrs-finder"], elems);
  if (!elems["uf-res-metode"].textContent.includes("Pour over")) {
    throw new Error("udstyrs-finder default failed: " + elems["uf-res-metode"].textContent);
  }
  smagVal = "espresso";
  elems["uf-budget"].value = "over5500";
  elems["uf-form"].dispatch("submit");
  if (!elems["uf-res-metode"].textContent.includes("espresso")) {
    throw new Error("udstyrs-finder espresso update failed: " + elems["uf-res-metode"].textContent);
  }
  elems["uf-kopper"].value = "99";
  elems["uf-form"].dispatch("submit");
  if (elems["uf-kopper"].getAttribute("aria-invalid") !== "true" || elems["uf-kopper-err"].hidden) {
    throw new Error("udstyrs-finder validation failed");
  }
}

// 2. kaffe-beregner
{
  let styrkeVal = "balanceret";
  const elems = {
    "kb-form": makeEl("kb-form", "form", {
      querySelector(sel) {
        if (sel.indexOf('name="styrke"') !== -1) return { value: styrkeVal };
        return null;
      },
    }),
    "kb-kopper": makeEl("kb-kopper", "input", { value: "2" }),
    "kb-kopper-err": makeEl("kb-kopper-err", "p", { hidden: true }),
    "kb-vand": makeEl("kb-vand", "input", { value: "400" }),
    "kb-vand-err": makeEl("kb-vand-err", "p", { hidden: true }),
    "kb-pris": makeEl("kb-pris", "select", { value: "mellem" }),
    "kb-sammenlign": makeEl("kb-sammenlign", "select", { value: "standard" }),
    "kb-udstyr": makeEl("kb-udstyr", "select", { value: "1200" }),
    "kb-metode": makeEl("kb-metode", "select", { value: "filter" }),
    "kb-out-gram": makeEl("kb-out-gram", "span"),
    "kb-out-ratio": makeEl("kb-out-ratio", "span"),
    "kb-out-kg": makeEl("kb-out-kg", "span"),
    "kb-out-boenner": makeEl("kb-out-boenner", "span"),
    "kb-out-kapsel": makeEl("kb-out-kapsel", "span"),
    "kb-out-cafe": makeEl("kb-out-cafe", "span"),
    "kb-out-summary": makeEl("kb-out-summary", "p"),
    "kb-out-payback": makeEl("kb-out-payback", "p"),
  };
  runScript(payload["kaffe-beregner"], elems);
  if (!elems["kb-out-gram"].textContent.includes("24")) {
    throw new Error("kaffe-beregner default failed: " + elems["kb-out-gram"].textContent);
  }
  elems["kb-metode"].value = "pourover";
  elems["kb-vand"].value = "480";
  elems["kb-form"].dispatch("submit");
  if (!elems["kb-out-gram"].textContent.includes("30")) {
    throw new Error("kaffe-beregner pourover failed: " + elems["kb-out-gram"].textContent);
  }
  elems["kb-vand"].value = "5";
  elems["kb-form"].dispatch("submit");
  if (elems["kb-vand"].getAttribute("aria-invalid") !== "true" || elems["kb-vand-err"].hidden) {
    throw new Error("kaffe-beregner validation failed");
  }
}

// 3. kaffeabonnement-sammenligner
{
  let ristVal = "alle";
  let formVal = "hele";
  const cards = [
    makeEl("c1", "li", { attrs: { "data-roasts": "mellem,moerk", "data-tier": "budget", "data-flexible": "ja", "data-forms": "hele,formalet" } }),
    makeEl("c2", "li", { attrs: { "data-roasts": "lys,mellem", "data-tier": "special", "data-flexible": "ja", "data-forms": "hele" } }),
    makeEl("c3", "li", { attrs: { "data-roasts": "mellem", "data-tier": "special", "data-flexible": "nej", "data-forms": "hele,formalet" } }),
  ];
  const elems = {
    "ka-form": makeEl("ka-form", "form", {
      querySelector(sel) {
        if (sel.indexOf('name="ristning"') !== -1) return { value: ristVal };
        if (sel.indexOf('name="form"') !== -1) return { value: formVal };
        return null;
      },
    }),
    "ka-kopper": makeEl("ka-kopper", "input", { value: "3" }),
    "ka-kopper-err": makeEl("ka-kopper-err", "p", { hidden: true }),
    "ka-pris": makeEl("ka-pris", "select", { value: "alle" }),
    "ka-gram": makeEl("ka-gram", "select", { value: "14" }),
    "ka-frekvens": makeEl("ka-frekvens", "select", { value: "auto" }),
    "ka-fleksibel": makeEl("ka-fleksibel", "input", { checked: false }),
    "ka-out-kg": makeEl("ka-out-kg", "span"),
    "ka-out-aar": makeEl("ka-out-aar", "span"),
    "ka-out-plan": makeEl("ka-out-plan", "span"),
    "ka-out-budget": makeEl("ka-out-budget", "span"),
    "ka-out-advice": makeEl("ka-out-advice", "p"),
    "ka-filter-count": makeEl("ka-filter-count", "p"),
  };
  runScript(payload["kaffeabonnement-sammenligner"], elems, () => cards);
  if (!elems["ka-out-kg"].textContent.includes("1,26")) {
    throw new Error("sammenligner kg calc failed: " + elems["ka-out-kg"].textContent);
  }
  ristVal = "lys";
  elems["ka-pris"].value = "special";
  elems["ka-form"].dispatch("submit");
  if (cards[0].hidden !== true || cards[1].hidden !== false || cards[2].hidden !== true) {
    throw new Error("sammenligner filter failed");
  }
}
console.log("JS_OK");
"""
        scripts_payload = {}
        for slug in TOOL_SLUGS:
            scripts = re.findall(r"<script>(.*?)</script>", self.by_slug[slug].body, re.S)
            scripts_payload[slug] = scripts[0]

        proc = subprocess.run(
            [node, "-e", harness],
            input=json.dumps(scripts_payload),
            text=True,
            capture_output=True,
            cwd=ROOT,
        )
        self.assertEqual(proc.returncode, 0, f"Node JS-test fejlede:\n{proc.stderr}\n{proc.stdout}")
        self.assertIn("JS_OK", proc.stdout)


if __name__ == "__main__":
    unittest.main()
