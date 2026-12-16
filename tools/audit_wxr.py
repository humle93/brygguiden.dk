"""Offline-only. python3 tools/audit_wxr.py /path/to/wordpress.xml"""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from sitegen.editorial import reason


def audit(path):
    count = 0
    flags = []
    for _, item in ET.iterparse(path):
        if item.tag != "item":
            continue
        def wp(field):
            return item.findtext("{*}" + field, "")
        kind = wp("post_type")
        if kind in ("post", "page") and wp("status") == "publish":
            count += 1
            issue = reason(wp("post_name"), wp("title"),
                           *[e.text or "" for e in item.findall("{*}encoded")])
            if issue:
                flags.append((int(wp("post_id")), kind, issue))
        item.clear()
    if not count:
        raise ValueError("Ingen publicerede sider eller indlæg i eksporten")
    return count, flags


if __name__ == "__main__":
    total, findings = audit(Path(sys.argv[1]))
    print(f"{total} undersøgt, {len(findings)} til kontrol")
    for row in findings:
        print(*row)
