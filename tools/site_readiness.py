#!/usr/bin/env python3
"""Read-only public-site readiness probe. Does not follow redirects or modify sites."""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

CHECKS = {
    "brygguiden.dk": ("/", "/sitemap_index.xml", "/udstyrs-finder/", "/kaffe-beregner/", "/ads.txt"),
    "steamgears.eu": ("/",),
    "warpstorm.online": ("/",),
}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, msg, headers, newurl):
        return None


def targets():
    return [f"https://{host}{path}" for host, paths in CHECKS.items() for path in paths]


def probe(url, opener=None):
    if url not in targets():
        raise ValueError("Only audited public HTTPS URLs are allowed")
    opener = opener or urllib.request.build_opener(NoRedirect)
    request = urllib.request.Request(url, method="GET", headers={"User-Agent": "ReadOnlySiteAudit/1.0"})
    try:
        with opener.open(request, timeout=10) as response:
            status = response.status
    except urllib.error.HTTPError as error:
        status = error.code
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return {"url": url, "http": None, "result": "unreachable", "detail": str(error)[:160]}
    return {"url": url, "http": status, "result": "ok" if status == 200 else "needs_review"}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv != ["--offline"]:
        raise SystemExit("Usage: site_readiness.py [--offline]")
    offline = bool(argv)
    results = ([{"url": url, "http": None, "result": "not_checked"} for url in targets()]
               if offline else [probe(url) for url in targets()])
    report = {"checked_at": datetime.now(timezone.utc).isoformat(),
              "mode": "offline" if offline else "live", "checks": results}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as handle:
            handle.write("## Read-only site readiness\n\n")
            handle.write("| URL | HTTP | Status |\n|---|---:|---|\n")
            for item in results:
                handle.write(f"| {item['url']} | {item['http'] or '—'} | {item['result']} |\n")
            handle.write("\nNo publication, login, or site mutation. HTTP status alone does not prove functionality.\n")
    return 0  # Monitoring records missing pages as findings; it must not mask other CI failures.


if __name__ == "__main__":
    raise SystemExit(main())
