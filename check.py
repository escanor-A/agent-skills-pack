#!/usr/bin/env python3
"""Check the catalog against GitHub: is each source still there, still licensed,
still maintained?

A catalog goes stale quietly. This reads the live repository metadata for every
entry and reports what changed since the date in catalog.json.

    python check.py
"""

import json
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

CATALOG = Path(__file__).with_name("catalog.json")
STALE_DAYS = 90


def load_catalog(path=CATALOG):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def repo_metadata(repo, timeout=30):
    """Live repository metadata from the GitHub API."""
    request = urllib.request.Request(
        "https://api.github.com/repos/{}".format(repo),
        headers={"Accept": "application/vnd.github+json", "User-Agent": "agent-skills-pack"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.load(response)


def main():
    catalog = load_catalog()
    checked_on = datetime.now(timezone.utc)
    problems = 0
    seen = {}

    for entry in catalog["skills"]:
        repo = entry["repo"]
        if repo not in seen:
            seen[repo] = repo_metadata(repo)
        meta = seen[repo]

        licence = (meta.get("license") or {}).get("spdx_id")
        pushed = datetime.strptime(meta["pushed_at"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
        age = (checked_on - pushed).days

        notes = []
        if meta.get("archived"):
            notes.append("repository is archived")
        if age > STALE_DAYS:
            notes.append("last push {} days ago".format(age))
        if entry["licence_source"] == "repo" and licence != entry["licence"]:
            notes.append("licence now {} (catalog says {})".format(licence, entry["licence"]))

        status = "ok" if not notes else "CHECK"
        if notes:
            problems += 1
        print("{:<6}{:<32}{:<40}{}".format(status, entry["name"], repo, "; ".join(notes)))

    print()
    print("{} entries checked against GitHub, {} need a look.".format(len(catalog["skills"]), problems))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
