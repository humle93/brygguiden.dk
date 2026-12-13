#!/usr/bin/env python3
"""Skrivebeskyttet fase 2-kontrol af Brygguidens SVG-filer, objektcache og kladder."""

import argparse
import base64
from concurrent.futures import ThreadPoolExecutor
import json
import os
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener
from xml.etree import ElementTree

from brygguiden_push import ROOT, draft_paths, parse_draft


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def get(path, credentials=None):
    headers = {"User-Agent": "curl/8.5.0"}
    if credentials:
        headers["Authorization"] = "Basic " + credentials
    request = Request("https://brygguiden.dk" + path, headers=headers)
    with build_opener(NoRedirect()).open(request, timeout=15) as response:
        if response.status != 200:
            raise ValueError(f"{path}: HTTP {response.status}")
        body = response.read(4_000_001)
        if len(body) > 4_000_000:
            raise ValueError(f"{path}: svaret er for stort")
        return response.headers, body


def verify_svg(slug):
    headers, body = get(f"/wp-content/uploads/brygguiden/img/{slug}.svg")
    if headers.get_content_type() != "image/svg+xml":
        raise ValueError(f"{slug}: forkert SVG-medietype")
    if ElementTree.fromstring(body).tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError(f"{slug}: ugyldig SVG-rod")


def cache_counts(body):
    for comment in re.findall(rb"<!--(.*?)-->", body, re.S):
        match = re.search(rb"Object Caching\s+(\d+)/(\d+) objects using Disk\b", comment, re.I)
        if match:
            hits, total = map(int, match.groups())
            if 0 < hits <= total:
                return hits, total
    raise ValueError("Ingen W3TC-kommentar med positive diskcache-træffere")


def draft_slugs(credentials):
    slugs = set()
    for collection in ("posts", "pages"):
        page = 1
        while True:
            query = urlencode(dict(status="draft", context="edit", per_page=100,
                                   page=page, _fields="slug,status"))
            headers, body = get(f"/wp-json/wp/v2/{collection}?{query}", credentials)
            items = json.loads(body)
            if not isinstance(items, list):
                raise ValueError(f"{collection}: ugyldig REST-liste")
            for item in items:
                if item["status"] == "draft":
                    slugs.add(item["slug"])
            if page >= int(headers["X-WP-TotalPages"]):
                break
            page += 1
    return slugs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drafts", action="store_true", help="kontrollér også WP-kladder med WP_USER og WP_APP_PASSWORD")
    parser.add_argument("--post-id", type=int, help="kontrollér aktuel status for et kendt testindlæg")
    args = parser.parse_args()
    if args.post_id is not None and args.post_id < 1:
        parser.error("--post-id skal være positiv")
    paths = draft_paths()
    expected = {parse_draft(path)["slug"] for path in paths}
    assets = {path.stem for path in (ROOT / "assets/img").glob("*.svg")}
    if len(paths) != 63 or len(expected) != 63 or expected != assets:
        raise ValueError("Kladder og SVG-manifest skal matche 1:1 for alle 63 slugs")
    errors = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs = {slug: pool.submit(verify_svg, slug) for slug in sorted(expected)}
        for slug, job in jobs.items():
            try:
                job.result()
            except (OSError, ValueError, ElementTree.ParseError) as exc:
                errors.append(f"{slug}: {exc}")
    print(f"SVG: {len(expected) - len(errors)}/{len(expected)}")
    for error in errors:
        print(error, file=sys.stderr)
    _, body = get(f"/?bg_cache_check={time.time_ns()}")
    hits, total = cache_counts(body)
    print(f"W3TC Disk: {hits}/{total}")
    if args.drafts or args.post_id is not None:
        user, password = os.getenv("WP_USER"), os.getenv("WP_APP_PASSWORD")
        if not user or not password:
            raise ValueError("REST-kontrollen kræver WP_USER og WP_APP_PASSWORD")
        credentials = base64.b64encode(f"{user}:{password}".encode()).decode("ascii")
    if args.post_id is not None:
        _, payload = get(f"/wp-json/wp/v2/posts/{args.post_id}?context=edit&_fields=id,status", credentials)
        post = json.loads(payload)
        if post.get("id") != args.post_id or post.get("status") != "draft":
            raise ValueError("Testindlægget har ikke den forventede id og kladdestatus")
        print(f"Testindlæg {args.post_id}: draft")
    if args.drafts:
        missing = expected - draft_slugs(credentials)
        if missing:
            raise ValueError("Mangler som kladder: " + ", ".join(sorted(missing)))
        print("WordPress: 63/63 forventede kladdeslugs")
    return int(bool(errors))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (HTTPError, URLError, OSError, ValueError, TypeError, KeyError) as exc:
        sys.exit(f"Kontrol mislykkedes: {exc}")
