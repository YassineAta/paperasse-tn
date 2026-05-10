#!/usr/bin/env python3
"""
paperasse-tn — Live link checker for data/sources.json.

Walks every entry, HEADs the URL (falls back to GET), records HTTP status,
updates last_checked. Flags stale (>90d) or dead (>=400) links.

Usage:
  python evals/check_sources.py
  python evals/check_sources.py --update   # write back to sources.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

try:
    import urllib.request
    import urllib.error
except ImportError:
    sys.exit("stdlib urllib unavailable")

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "data" / "sources.json"
STALE_DAYS = 90


def head_or_get(url: str, timeout: int = 10) -> int:
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "paperasse-tn-link-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status
    except urllib.error.HTTPError as e:
        if e.code == 405:
            req = urllib.request.Request(url, method="GET", headers={"User-Agent": "paperasse-tn-link-check/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    return r.status
            except Exception:
                return 0
        return e.code
    except Exception:
        return 0


def walk_entries(node, path=""):
    if isinstance(node, dict):
        if "url" in node and isinstance(node["url"], str):
            yield path, node
        for k, v in node.items():
            yield from walk_entries(v, f"{path}.{k}" if path else k)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk_entries(v, f"{path}[{i}]")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--update", action="store_true", help="Write status back to sources.json")
    args = ap.parse_args()

    data = json.loads(SOURCES.read_text(encoding="utf-8"))
    today = dt.date.today().isoformat()
    stale_cutoff = dt.date.today() - dt.timedelta(days=STALE_DAYS)

    dead, stale, ok = [], [], []
    for path, entry in walk_entries(data):
        url = entry["url"]
        status = head_or_get(url)
        entry_status = "verified" if 200 <= status < 400 else "dead"
        last = entry.get("last_checked")
        if last:
            try:
                last_date = dt.date.fromisoformat(last)
                if last_date < stale_cutoff:
                    stale.append((path, url))
            except ValueError:
                pass
        if entry_status == "dead":
            dead.append((path, url, status))
        else:
            ok.append((path, url))
        if args.update:
            entry["last_checked"] = today
            entry["status"] = entry_status
            entry["http_status"] = status
        print(f"[{status:>3}] {path:<60} {url}")

    print(f"\n{len(ok)} ok | {len(dead)} dead | {len(stale)} stale (>{STALE_DAYS}d)")
    if dead:
        print("\nDEAD:")
        for p, u, s in dead:
            print(f"  {s} {p} {u}")

    if args.update:
        SOURCES.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nWrote {SOURCES}")
    return 1 if dead else 0


if __name__ == "__main__":
    raise SystemExit(main())
