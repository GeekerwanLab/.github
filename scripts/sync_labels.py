#!/usr/bin/env python3
"""Synchronize GeekerwanLab organization labels across all active repositories in parallel via gh CLI."""
import argparse
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

DEFAULT_REPOS = [
    "GeekerwanLab/.github",
    "GeekerwanLab/GLaDiOS",
    "GeekerwanLab/bcd-games",
    "GeekerwanLab/wine",
    "GeekerwanLab/fex",
    "GeekerwanLab/dxmt",
    "GeekerwanLab/mesa-kosmickrisp",
    "GeekerwanLab/moltenvk",
    "GeekerwanLab/dxc-mingw",
    "GeekerwanLab/tolkara",
    "GeekerwanLab/macos-on-ios-public",
    "GeekerwanLab/unity-mono",
    "GeekerwanLab/mono-corefx",
    "GeekerwanLab/vendor-archives",
    "GeekerwanLab/GeekerwanLab.github.io",
]


def sync_one(repo: str, label: dict) -> tuple[str, str, int, str]:
    res = subprocess.run([
        "gh", "label", "create", label["name"],
        "--repo", repo,
        "--color", label["color"],
        "--description", label["description"],
        "--force",
    ], capture_output=True, text=True)
    return repo, label["name"], res.returncode, res.stderr.strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repos", nargs="*", help="Target owner/repo list (defaults to all active GLaDiOS repos)")
    parser.add_argument("--workers", type=int, default=12)
    args = parser.parse_args()
    labels = json.loads((Path(__file__).resolve().parents[1] / "labels.json").read_text())
    repos = args.repos or DEFAULT_REPOS
    tasks = [(r, l) for r in repos for l in labels]
    errors = []
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for f in as_completed([pool.submit(sync_one, r, l) for r, l in tasks]):
            repo, name, rc, err = f.result()
            if rc != 0:
                errors.append((repo, name, err))
    print(f"Synced {len(tasks)} labels across {len(repos)} repos ({len(errors)} errors).")
    for e in errors:
        print("  [WARN]", e)


if __name__ == "__main__":
    main()
