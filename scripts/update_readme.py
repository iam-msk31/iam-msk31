#!/usr/bin/env python3
"""Auto-updates the Latest Repositories & Recent Activity section in README.md."""

import json
import os
import re
import urllib.request
from datetime import datetime, timezone

USERNAME = os.environ.get("GITHUB_USERNAME", "iam-msk31")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
README_PATH = "README.md"

START_MARKER = "<!-- AUTO-UPDATE:REPOS:START -->"
END_MARKER = "<!-- AUTO-UPDATE:REPOS:END -->"


def github_get(url: str):
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": f"{USERNAME}-readme-updater",
            **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_date(iso_str: str) -> str:
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        return dt.strftime("%b %d, %Y")
    except Exception:
        return iso_str[:10]


def build_repos_block(repos: list) -> str:
    # Filter out the profile repo itself and forks, sort by most recently pushed
    filtered = [
        r for r in repos
        if r.get("name", "").lower() != USERNAME.lower() and not r.get("fork", False)
    ]
    filtered.sort(key=lambda r: r.get("pushed_at", ""), reverse=True)
    top = filtered[:6]

    if not top:
        return "_No public repositories found yet._"

    lines = [
        "| Repository | Description | Language | Updated | Stars |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    for r in top:
        name = r["name"]
        url = r["html_url"]
        desc = (r.get("description") or "No description yet.").replace("|", "\\|").strip()
        lang = r.get("language") or "—"
        updated = format_date(r.get("pushed_at", ""))
        stars = r.get("stargazers_count", 0)
        lines.append(f"| [**{name}**]({url}) | {desc} | `{lang}` | {updated} | ⭐ {stars} |")

    now_utc = datetime.now(timezone.utc).strftime("%b %d, %Y %H:%M UTC")
    lines.append("")
    lines.append(f"<sub>⏱ Auto-updated every 6 hours via GitHub Actions · Last update: `{now_utc}`</sub>")
    return "\n".join(lines)


def main():
    repos = github_get(
        f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=pushed"
    )
    new_block = f"{START_MARKER}\n{build_repos_block(repos)}\n{END_MARKER}"

    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        re.DOTALL,
    )
    if not pattern.search(content):
        raise SystemExit(
            f"Markers {START_MARKER} / {END_MARKER} not found in {README_PATH}"
        )

    updated = pattern.sub(new_block, content, count=1)
    with open(README_PATH, "w", encoding="utf-8") as f:
        f.write(updated)
    print(f"Updated {README_PATH} with {min(len(repos), 6)} repositories.")


if __name__ == "__main__":
    main()
