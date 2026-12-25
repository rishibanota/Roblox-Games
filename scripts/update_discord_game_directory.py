#!/usr/bin/env python3
"""Post the game table from README.md to a Discord webhook."""
from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

TABLE_HEADING = "🎮 Play the games"
LINK_RE = re.compile(r"\[([^\]]+)\]\((https://www\.roblox\.com/[^)]+)\)")


def read_games(markdown: str) -> list[tuple[str, str]]:
    lines = markdown.splitlines()
    try:
        start = next(i for i, line in enumerate(lines) if TABLE_HEADING in line)
    except StopIteration as exc:
        raise ValueError("README.md has no '🎮 Play the games' section") from exc

    games: list[tuple[str, str]] = []
    for line in lines[start + 1 :]:
        if not line.strip().startswith("|"):
            if games:
                break
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not cells or cells[0].lower() == "game" or all(set(c) <= {"-", ":", " "} for c in cells[0]):
            continue
        if len(cells) < 4:
            continue
        match = LINK_RE.search(cells[-1])
        if match:
            title = cells[0].strip().strip("*")
            games.append((title, match.group(2)))
    if not games:
        raise ValueError("No linked Roblox game rows found in the README table")
    return games


def main() -> int:
    webhook = os.environ.get("DISCORD_ROBLOX_WEBHOOK", "").strip()
    if not webhook.startswith("https://discord.com/api/webhooks/"):
        print("DISCORD_ROBLOX_WEBHOOK is missing or invalid", file=sys.stderr)
        return 2

    games = read_games(Path("README.md").read_text(encoding="utf-8-sig"))
    lines = ["🎮 **All public Roblox games**", "Current list from the Roblox-Games README:", ""]
    for title, url in games:
        lines.extend((f"**{title}**", url, ""))
    lines.append("Add or edit a row in the README game table to refresh this directory.")
    content = "\n".join(lines)
    if len(content) > 1900:
        raise ValueError(f"Discord post is {len(content)} characters; split the directory into multiple posts")

    request = urllib.request.Request(
        webhook + "?wait=true",
        data=json.dumps({"content": content}, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "RobloxGamesDirectory/1.0"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            print(f"Discord accepted {len(games)} game links (HTTP {response.status}).")
    except urllib.error.HTTPError as exc:
        print(f"Discord webhook failed with HTTP {exc.code}: {exc.read().decode('utf-8', 'replace')}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"Could not reach Discord: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
