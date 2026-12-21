"""Apply reviewed Rank Math titles only. Run on host with WP-CLI, default dry run."""
import argparse
import json
import subprocess
from pathlib import Path
from urllib.parse import urlsplit

PLAN = Path(__file__).resolve().parents[1] / "deploy/seo-brygguiden.json"


def wp(*args):
    return subprocess.check_output(["wp", *args], text=True).strip()


def changes(titles):
    if wp("option", "get", "home").rstrip("/") != "https://brygguiden.dk":
        raise ValueError("Forkert WordPress-installation")
    wp("plugin", "is-active", "seo-by-rank-math")
    for slug, title in titles.items():
        if not 0 < len(title) <= 58:
            raise ValueError(slug)
        ids = wp("post", "list", "--post_type=post,page", "--post_status=publish",
                 "--name=" + slug, "--format=ids")
        if not ids.isdigit() or urlsplit(wp("post", "url", ids)).path != f"/{slug}/":
            raise ValueError("Kontrollér den kanoniske adresse for " + slug)
        rows = json.loads(wp("post", "meta", "list", ids, "--keys=rank_math_title",
                             "--format=json"))
        old = [r["meta_value"] for r in rows if r["meta_key"] == "rank_math_title"]
        if len(old) > 1:
            raise ValueError("Flere titler for " + slug)
        if old != [title]:
            yield dict(slug=slug, id=ids, before=old, after=title)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", type=Path, metavar="NEW_BACKUP_JSON")
    args = parser.parse_args()
    updates = list(changes(json.loads(PLAN.read_text())["titles"]))
    data = json.dumps(updates, ensure_ascii=False, indent=2)
    print(data)
    if args.apply and updates:
        with args.apply.open("x") as backup:
            backup.write(data)
        for row in updates:
            wp("post", "meta", "update", row["id"], "rank_math_title", row["after"])
            if wp("post", "meta", "get", row["id"], "rank_math_title") != row["after"]:
                raise RuntimeError(row["slug"])


if __name__ == "__main__":
    main()
