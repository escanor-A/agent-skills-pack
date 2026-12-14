#!/usr/bin/env python3
"""Install one agent skill from the catalog into a skills folder.

Standard library only. Nothing is vendored in this repository: the script
downloads the upstream repository at the commit pinned in catalog.json and
writes out only the folder for the skill you asked for, licence file included.

    python install.py --list
    python install.py --install xlsx
    python install.py --install xlsx --dest ./skills
"""

import argparse
import io
import json
import shutil
import sys
import tarfile
import urllib.request
from pathlib import Path

CATALOG = Path(__file__).with_name("catalog.json")
DEFAULT_DEST = Path.home() / ".claude" / "skills"


def load_catalog(path=CATALOG):
    """Read the catalog (a dict with a 'skills' list)."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def find_entry(catalog, name):
    """Return the entry with this name, or None."""
    for entry in catalog["skills"]:
        if entry["name"] == name:
            return entry
    return None


def download_repo(entry, timeout=60):
    """Download the upstream repository at the pinned commit as a tarball."""
    url = "https://codeload.github.com/{}/tar.gz/{}".format(entry["repo"], entry["ref"])
    with urllib.request.urlopen(url, timeout=timeout) as response:
        return response.read()


def archive_prefix(entry):
    """The top-level folder inside the tarball, e.g. 'superpowers-522986da.../'."""
    repo_name = entry["repo"].split("/")[1]
    return "{}-{}/".format(repo_name, entry["ref"])


def extract_skill(data, entry, dest):
    """Write only the files inside the skill's folder into dest.

    Returns the list of relative paths written. Refuses any archive member
    that would land outside dest.
    """
    prefix = archive_prefix(entry) + entry["path"].strip("/") + "/"
    dest = dest.resolve()
    written = []
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        for member in tar.getmembers():
            if not member.name.startswith(prefix) or not member.isfile():
                continue
            relative = member.name[len(prefix):]
            target = (dest / relative).resolve()
            if dest != target and dest not in target.parents:
                raise ValueError("unsafe path in archive: {}".format(member.name))
            target.parent.mkdir(parents=True, exist_ok=True)
            with tar.extractfile(member) as source:
                target.write_bytes(source.read())
            written.append(relative)
    return written


def fetch_licence(entry):
    """Return the text of the upstream licence file, or None."""
    if entry["licence_source"] != "repo" or not entry["licence_path"]:
        return None
    url = "https://raw.githubusercontent.com/{}/{}/{}".format(
        entry["repo"], entry["ref"], entry["licence_path"]
    )
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()


def show_list(catalog, category=None):
    print("{:<32}{:<16}{:<10}{}".format("SKILL", "CATEGORY", "LICENCE", "SOURCE"))
    for entry in catalog["skills"]:
        if category and entry["category"] != category:
            continue
        source = "{}/{}".format(entry["repo"], entry["path"])
        print("{:<32}{:<16}{:<10}{}".format(entry["name"], entry["category"], entry["licence"], source))


def install(entry, dest_root, force=False):
    """Install one entry and print what happened. Returns the target path."""
    source_url = "https://github.com/{}/tree/{}/{}".format(entry["repo"], entry["ref"], entry["path"])

    if entry["install"] == "link-only":
        print("{} is link-only, so nothing is copied.".format(entry["name"]))
        print("reason: the upstream folder carries no licence file")
        print("read it here: {}".format(source_url))
        return None

    dest = Path(dest_root).expanduser() / entry["name"]
    if dest.exists() and not force:
        sys.exit("{} already exists. Use --force to replace it.".format(dest))
    if dest.exists():
        shutil.rmtree(dest)

    written = extract_skill(download_repo(entry), entry, dest)

    licence = fetch_licence(entry)
    if licence is not None:
        licence_name = Path(entry["licence_path"]).name
        if licence_name not in written:
            (dest / licence_name).write_bytes(licence)
            written.append(licence_name)

    print("installed {} ({} files) -> {}".format(entry["name"], len(written), dest))
    print("source:  {}".format(source_url))
    print("licence: {}".format(entry["licence"]))
    return dest


def main():
    parser = argparse.ArgumentParser(description="Install one agent skill from the catalog.")
    parser.add_argument("--list", action="store_true", help="list the catalog")
    parser.add_argument("--category", help="with --list, show one category only")
    parser.add_argument("--install", metavar="NAME", help="install this skill")
    parser.add_argument("--dest", default=str(DEFAULT_DEST), help="skills folder (default: ~/.claude/skills)")
    parser.add_argument("--force", action="store_true", help="replace an existing copy")
    args = parser.parse_args()

    catalog = load_catalog()

    if args.list or not args.install:
        show_list(catalog, args.category)
        return

    entry = find_entry(catalog, args.install)
    if entry is None:
        sys.exit("unknown skill: {} (try --list)".format(args.install))
    install(entry, args.dest, force=args.force)


if __name__ == "__main__":
    main()
