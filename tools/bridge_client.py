#!/usr/bin/env python3
"""Brygguiden – klient til broen mellem Command Center og WordPress.

Signerer alle kald med HMAC (se docs/BRIDGE-CONTRACT.md), genbruger job-id ved
netværksfejl, så et gentaget kald ikke udfører handlingen to gange.

Miljø:
    BRIDGE_SECRET      hemmelighed fra wp-config.php (påkrævet)
    BRIDGE_URL         standard: https://brygguiden.dk/wp-json/brygguiden/v1
    WP_USER            WordPress-bruger til applikationsadgangskoden
    WP_APP_PASSWORD    applikationsadgangskoden (Brugere -> Profil)

Brug:
    python3 tools/bridge_client.py check_permissions --apply
    python3 tools/bridge_client.py install_dependencies --apply
    python3 tools/bridge_client.py job 20261201-kaffekvaern
    python3 tools/bridge_client.py audit
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import sys
import time
import urllib.error
import urllib.request
import uuid

DEFAULT_URL = "https://brygguiden.dk/wp-json/brygguiden/v1"
MUTATING = {"install_dependencies", "ensure_options", "write_ads_txt", "import_draft", "publish_job"}
READ_ONLY = {"check_permissions", "report"}


class BridgeError(RuntimeError):
    """Fejl der skal standse jobkørslen, ikke tie stille."""


def sign(secret: str, timestamp: str, body: str) -> str:
    """Samme formel som BG_Auth::verify i plugin'et."""
    return hmac.new(secret.encode("utf-8"), f"{timestamp}\n{body}".encode("utf-8"), hashlib.sha256).hexdigest()


def approval_signature(secret: str, job_id: str, content_hash: str) -> str:
    """Godkendelsessignatur til publish_job — kræver bevidst menneskeligt ja."""
    message = f"approve:{job_id}:{content_hash}"
    return hmac.new(secret.encode("utf-8"), message.encode("utf-8"), hashlib.sha256).hexdigest()


def new_job_id(prefix: str = "job") -> str:
    return f"{prefix}-{uuid.uuid4().hex[:16]}"


class BridgeClient:
    def __init__(self, base_url=None, secret=None, user=None, app_password=None, timeout=60):
        self.base = (base_url or os.environ.get("BRIDGE_URL") or DEFAULT_URL).rstrip("/")
        self.secret = secret if secret is not None else os.environ.get("BRIDGE_SECRET", "")
        self.user = user if user is not None else os.environ.get("WP_USER", "")
        self.app_password = app_password if app_password is not None else os.environ.get("WP_APP_PASSWORD", "")
        self.timeout = timeout

    def _headers(self, body: str, job_id: str, approval: str | None = None) -> dict:
        timestamp = str(int(time.time()))
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "brygguiden-bridge/0.1",
            "X-BG-Timestamp": timestamp,
            "X-BG-Job": job_id,
            "X-BG-Signature": sign(self.secret, timestamp, body),
        }
        if approval:
            headers["X-BG-Approval"] = approval
        if self.user and self.app_password:
            token = base64.b64encode(f"{self.user}:{self.app_password}".encode("utf-8")).decode("ascii")
            headers["Authorization"] = f"Basic {token}"
        return headers

    def _send(self, url: str, method: str, body: str, job_id: str, approval: str | None):
        request = urllib.request.Request(
            url,
            data=body.encode("utf-8") if method == "POST" else None,
            headers=self._headers(body, job_id, approval),
            method=method,
        )
        with urllib.request.urlopen(request, timeout=self.timeout) as response:
            return response.status, json.loads(response.read().decode("utf-8") or "null")

    def call(self, action: str, payload: dict | None = None, *, job_id: str | None = None, approval: str | None = None):
        if not self.secret:
            raise BridgeError("BRIDGE_SECRET mangler i miljøet.")

        job_id = job_id or new_job_id(action.replace("_", "-"))
        body = json.dumps({"action": action, "payload": payload or {}}, ensure_ascii=False)
        url = f"{self.base}/jobs"

        last_error: Exception | None = None
        for _ in range(2):
            try:
                return self._send(url, "POST", body, job_id, approval)
            except urllib.error.HTTPError as err:
                try:
                    return err.code, json.loads(err.read().decode("utf-8") or "null")
                except Exception:  # svar var ikke JSON
                    return err.code, {"error": f"HTTP {err.code}"}
            except Exception as err:  # netværk — samme job-id gør gentagelsen sikker
                last_error = err

        raise BridgeError(f"Netværksfejl efter to forsøg: {last_error}")

    def get_job(self, job_id: str):
        return self._send(f"{self.base}/jobs/{job_id}", "GET", "", job_id, None)

    def audit(self, limit: int = 20):
        return self._send(f"{self.base}/audit?limit={int(limit)}", "GET", "", new_job_id("audit"), None)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Klient til Brygguiden Bridge (tør som standard).")
    parser.add_argument("action", choices=sorted(MUTATING | READ_ONLY | {"job", "audit"}))
    parser.add_argument("--payload", type=json.loads, default=None, help="JSON med payload")
    parser.add_argument("--job", dest="job_id", default=None, help="genbrug et job-id")
    parser.add_argument("--apply", action="store_true", help="kør en muterende handling for alvor")
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args(argv)

    client = BridgeClient()

    if args.action == "job":
        if not args.job_id:
            parser.error("job kræver --job <job_id>")
        status, data = client.get_job(args.job_id)
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0 if status == 200 else 1

    if args.action == "audit":
        status, data = client.audit(args.limit)
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0 if status == 200 else 1

    if args.action in MUTATING and not args.apply:
        print(f"TØR KØRSEL: {args.action} ville blive sendt til {client.base}")
        print("Tilføj --apply (og BRIDGE_SECRET) for at udføre den.")
        return 0

    status, data = client.call(args.action, args.payload, job_id=args.job_id)
    print(json.dumps(data, ensure_ascii=False, indent=2))

    return 0 if status == 200 and data.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
